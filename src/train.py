
import os
import torch
import pandas as pd
import librosa

from datasets import Dataset
from transformers import (
    WhisperProcessor,
    WhisperForConditionalGeneration,
    Seq2SeqTrainingArguments,
    Seq2SeqTrainer
)
from dataclasses import dataclass
from typing import Any, Dict, List
import evaluate

MODEL_NAME = "openai/whisper-small"
OUTPUT_DIR = "models/finetuned_model"

TRAIN_FILE = "data/processed/train_clean.csv"
DEV_FILE = "data/processed/dev_clean.csv"

SAMPLING_RATE = 16000

processor = WhisperProcessor.from_pretrained(
    MODEL_NAME,
    language="Hindi",
    task="transcribe"
)

model = WhisperForConditionalGeneration.from_pretrained(
    MODEL_NAME
)

model.config.forced_decoder_ids = None
model.config.suppress_tokens = []
model.generation_config.language = "hi"
model.generation_config.task = "transcribe"

wer_metric = evaluate.load("wer")


def load_data(file_path):
    df = pd.read_csv(file_path)

    dataset = Dataset.from_pandas(
        df[["audio_path", "sentence"]],
        preserve_index=False
    )

    return dataset


def prepare_dataset(batch):
    audio_array, sampling_rate = librosa.load(
        batch["audio_path"],
        sr=SAMPLING_RATE,
        mono=True
    )

    batch["input_features"] = processor.feature_extractor(
        audio_array,
        sampling_rate=SAMPLING_RATE
    ).input_features[0]

    batch["labels"] = processor.tokenizer(
        batch["sentence"]
    ).input_ids

    return batch


train_dataset = load_data(TRAIN_FILE)
eval_dataset = load_data(DEV_FILE)

train_dataset = train_dataset.map(
    prepare_dataset,
    remove_columns=train_dataset.column_names
)

eval_dataset = eval_dataset.map(
    prepare_dataset,
    remove_columns=eval_dataset.column_names
)


@dataclass
class DataCollatorSpeechSeq2SeqWithPadding:

    processor: Any
    decoder_start_token_id: int

    def __call__(
        self,
        features: List[Dict[str, Any]]
    ) -> Dict[str, torch.Tensor]:

        input_features = [
            {"input_features": feature["input_features"]}
            for feature in features
        ]

        batch = self.processor.feature_extractor.pad(
            input_features,
            return_tensors="pt"
        )

        label_features = [
            {"input_ids": feature["labels"]}
            for feature in features
        ]

        labels_batch = self.processor.tokenizer.pad(
            label_features,
            return_tensors="pt"
        )

        labels = labels_batch["input_ids"].masked_fill(
            labels_batch.attention_mask.ne(1),
            -100
        )

        if (
            labels[:, 0] == self.decoder_start_token_id
        ).all().cpu().item():

            labels = labels[:, 1:]

        batch["labels"] = labels

        return batch


data_collator = DataCollatorSpeechSeq2SeqWithPadding(
    processor=processor,
    decoder_start_token_id=model.config.decoder_start_token_id
)


def compute_metrics(pred):
    pred_ids = pred.predictions

    if isinstance(pred_ids, tuple):
        pred_ids = pred_ids[0]

    label_ids = pred.label_ids.copy()

    label_ids[label_ids == -100] = processor.tokenizer.pad_token_id

    pred_str = processor.tokenizer.batch_decode(
        pred_ids,
        skip_special_tokens=True
    )

    label_str = processor.tokenizer.batch_decode(
        label_ids,
        skip_special_tokens=True
    )

    wer = wer_metric.compute(
        predictions=pred_str,
        references=label_str
    )

    return {"wer": wer}


training_args = Seq2SeqTrainingArguments(
    output_dir=OUTPUT_DIR,
    per_device_train_batch_size=1,
    per_device_eval_batch_size=1,
    gradient_accumulation_steps=8,
    learning_rate=1e-5,
    warmup_steps=100,
    num_train_epochs=3,
    fp16=True,
    eval_strategy="epoch",
    save_strategy="epoch",
    predict_with_generate=True,
    generation_max_length=128,
    logging_steps=25,
    report_to="none",
    load_best_model_at_end=True,
    metric_for_best_model="wer",
    greater_is_better=False,
    save_total_limit=2,
    gradient_checkpointing=True,
    dataloader_pin_memory=True
)


trainer = Seq2SeqTrainer(
    args=training_args,
    model=model,
    train_dataset=train_dataset,
    eval_dataset=eval_dataset,
    data_collator=data_collator,
    compute_metrics=compute_metrics,
    processing_class=processor
)

print("GPU:", torch.cuda.get_device_name(0))
print("CUDA available:", torch.cuda.is_available())
print("GPU memory:", torch.cuda.get_device_properties(0).total_memory / 1024**3, "GB")

trainer.train()

trainer.save_model(OUTPUT_DIR)
processor.save_pretrained(OUTPUT_DIR)

print("Whisper fine-tuning completed!")