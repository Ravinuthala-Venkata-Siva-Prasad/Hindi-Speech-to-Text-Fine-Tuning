
import os
import subprocess
import tempfile
import torch
import imageio_ffmpeg
import librosa

from transformers import WhisperProcessor, WhisperForConditionalGeneration
from src.text_normalizer import HindiTextNormalizer


class HindiSpeechRecognizer:

    def __init__(self, model_path="models/finetuned_model"):

        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found: {model_path}")

        self.ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

        self.processor = WhisperProcessor.from_pretrained(model_path)
        self.model = WhisperForConditionalGeneration.from_pretrained(
            model_path
        ).to(self.device)

        self.model.eval()

        self.model.generation_config.language = "hi"
        self.model.generation_config.task = "transcribe"

        self.normalizer = HindiTextNormalizer()

        print(f"Model loaded on {self.device}")
        print("FFmpeg loaded successfully")

    def transcribe(self, audio_path):

        if not os.path.isfile(audio_path):
            raise FileNotFoundError(audio_path)

        wav_path = None

        try:
            with tempfile.NamedTemporaryFile(
                suffix=".wav",
                delete=False
            ) as temp:
                wav_path = temp.name

            subprocess.run(
                [
                    self.ffmpeg_path,
                    "-y",
                    "-i", audio_path,
                    "-ac", "1",
                    "-ar", "16000",
                    "-c:a", "pcm_s16le",
                    wav_path
                ],
                check=True,
                capture_output=True,
                text=True
            )

            audio, _ = librosa.load(
                wav_path,
                sr=16000,
                mono=True
            )

            inputs = self.processor(
                audio,
                sampling_rate=16000,
                return_tensors="pt"
            )

            input_features = inputs.input_features.to(self.device)

            with torch.inference_mode():
                predicted_ids = self.model.generate(
                    input_features,
                    max_new_tokens=128
                )

            transcription = self.processor.batch_decode(
                predicted_ids,
                skip_special_tokens=True
            )[0]

            return self.normalizer.normalize(transcription)

        except subprocess.CalledProcessError as error:
            raise RuntimeError(
                f"Audio conversion failed: {error.stderr}"
            ) from error

        finally:
            if wav_path and os.path.exists(wav_path):
                os.remove(wav_path)
