
import os
import re
import gc
import json
import torch
import librosa
import pandas as pd

from tqdm import tqdm
from jiwer import wer, cer
from transformers import WhisperProcessor, WhisperForConditionalGeneration

TEST_PATH = "data/processed/test_clean.csv"
BASE_MODEL = "openai/whisper-small"
FINETUNED_MODEL = "models/finetuned_model"
OUTPUT_DIR = "results"

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def normalize_text(text):
    text = str(text).strip()
    text = re.sub(r"\s+", " ", text)
    return text


def evaluate_model(model_path, model_name, test_df):

    print(f"\nEvaluating: {model_name}")

    processor = WhisperProcessor.from_pretrained(
        model_path,
        language="Hindi",
        task="transcribe"
    )

    model = WhisperForConditionalGeneration.from_pretrained(
        model_path
    ).to(DEVICE)

    model.eval()

    model.generation_config.language = "hi"
    model.generation_config.task = "transcribe"

    references = []
    predictions = []

    for _, row in tqdm(test_df.iterrows(), total=len(test_df)):

        audio_path = row["audio_path"]
        reference = normalize_text(row["sentence"])

        audio, _ = librosa.load(
            audio_path,
            sr=16000,
            mono=True
        )

        inputs = processor(
            audio,
            sampling_rate=16000,
            return_tensors="pt"
        )

        input_features = inputs.input_features.to(DEVICE)

        with torch.inference_mode():
            predicted_ids = model.generate(
                input_features,
                max_new_tokens=128
            )

        prediction = processor.batch_decode(
            predicted_ids,
            skip_special_tokens=True
        )[0]

        references.append(reference)
        predictions.append(normalize_text(prediction))

    model_wer = wer(references, predictions)
    model_cer = cer(references, predictions)

    results_df = pd.DataFrame({
        "reference": references,
        "prediction": predictions
    })

    del model
    del processor

    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    gc.collect()

    return model_wer, model_cer, results_df


def main():

    if not os.path.exists(TEST_PATH):
        raise FileNotFoundError(f"Test dataset not found: {TEST_PATH}")

    if not os.path.exists(FINETUNED_MODEL):
        raise FileNotFoundError(
            f"Fine-tuned model not found: {FINETUNED_MODEL}"
        )

    test_df = pd.read_csv(TEST_PATH)

    test_df = test_df.dropna(
        subset=["audio_path", "sentence"]
    ).reset_index(drop=True)

    print("Test samples:", len(test_df))
    print("Device:", DEVICE)

    base_wer, base_cer, base_predictions = evaluate_model(
        BASE_MODEL,
        "Base Whisper",
        test_df
    )

    base_predictions.to_csv(
        f"{OUTPUT_DIR}/base_model_predictions.csv",
        index=False,
        encoding="utf-8-sig"
    )

    fine_wer, fine_cer, fine_predictions = evaluate_model(
        FINETUNED_MODEL,
        "Fine-tuned Whisper",
        test_df
    )

    comparison = pd.DataFrame({
        "Model": ["Base Whisper", "Fine-tuned Whisper"],
        "WER": [base_wer, fine_wer],
        "CER": [base_cer, fine_cer]
    })

    comparison.to_csv(
        f"{OUTPUT_DIR}/comparison_results.csv",
        index=False
    )

    fine_predictions.to_csv(
        f"{OUTPUT_DIR}/finetuned_model_predictions.csv",
        index=False,
        encoding="utf-8-sig"
    )

    metrics = {
        "test_samples": len(test_df),
        "base_model": {
            "WER": base_wer,
            "CER": base_cer
        },
        "finetuned_model": {
            "WER": fine_wer,
            "CER": fine_cer
        },
        "WER_improvement_percentage_points": (
            base_wer - fine_wer
        ) * 100,
        "CER_improvement_percentage_points": (
            base_cer - fine_cer
        ) * 100
    }

    with open(
        f"{OUTPUT_DIR}/evaluation_metrics.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(metrics, file, indent=4, ensure_ascii=False)

    print("\nFINAL COMPARISON")
    print(comparison.to_string(index=False))
    print("\nEvaluation completed successfully.")


if __name__ == "__main__":
    main()
