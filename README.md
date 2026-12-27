# Hindi Speech-to-Text Fine-Tuning using Whisper

An automatic speech recognition (ASR) project that fine-tunes OpenAI Whisper Small on the Mozilla Common Voice Hindi dataset to improve Hindi speech transcription.

Developed as part of the **MySivi AI Engineer Intern assignment**.

## Project Overview

This project fine-tunes the pre-trained `openai/whisper-small` model to recognize and transcribe Hindi speech.

The project includes:
- Hindi audio dataset preprocessing.
- Whisper Small fine-tuning.
- Model evaluation using Word Error Rate (WER) and Character Error Rate (CER).
- Comparison between the base and fine-tuned Whisper models.
- FastAPI-based speech-to-text application.
- Four sample Hindi audio files for demonstration.

## Objectives

1. Fine-tune Whisper Small for Hindi speech recognition.
2. Improve transcription accuracy on Hindi audio.
3. Evaluate the base and fine-tuned models.
4. Develop an application for uploading audio and generating Hindi transcriptions.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Speech Recognition | OpenAI Whisper |
| Deep Learning | PyTorch |
| Dataset | Mozilla Common Voice Hindi |
| Audio Processing | Librosa, FFmpeg |
| Evaluation | jiwer |
| Backend | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Model Training | Hugging Face Transformers |
| Version Control | Git, GitHub |

## Dataset

**Dataset:** Mozilla Common Voice Hindi

The dataset contains Hindi speech recordings and their corresponding text transcriptions.

| Dataset Split | Number of Records |
|---|---:|
| Training | 4,907 |
| Validation | 2,622 |
| Testing | 3,317 |
| **Total** | **10,846** |

Dataset structure:

```text
data/
├── train.tsv
├── dev.tsv
├── test.tsv
└── clips/
```

The training data is used for fine-tuning, validation data for model evaluation during training, and the held-out test data for final performance comparison.

## Audio Samples

Four Hindi audio samples are included in the `audio_samples/` directory for demonstration and testing.

```text
audio_samples/
├── common_voice_hi_23795244.mp3
├── common_voice_hi_23795251.mp3
├── common_voice_hi_23796043.mp3
└── common_voice_hi_23796046.mp3
```

These samples can be uploaded through the web application to test Hindi speech transcription.

## Model Fine-Tuning

| Parameter | Configuration |
|---|---|
| Base Model | openai/whisper-small |
| Language | Hindi |
| Task | Speech-to-Text |
| Epochs | 3 |
| Batch Size | 1 |
| Gradient Accumulation | 8 |
| Learning Rate | 1e-5 |
| Precision | FP16 |
| Evaluation Metric | WER |
| Framework | Hugging Face Transformers |

The fine-tuned model is saved in:

```text
models/finetuned_model/
```

## Evaluation Results

The base Whisper model and fine-tuned Whisper model were evaluated using the held-out Hindi test dataset.

| Model | WER | CER |
|---|---:|---:|
| Base Whisper | 75.87% | 35.89% |
| Fine-tuned Whisper | **35.72%** | **12.41%** |

### Performance Improvement

- Relative WER reduction: **52.91%**
- Relative CER reduction: **65.41%**

The fine-tuned model achieved lower WER and CER than the original Whisper model on the evaluated test dataset.

### Evaluation Metrics

**Word Error Rate (WER)**

```text
WER = (S + D + I) / N
```

**Character Error Rate (CER)**

```text
CER = (Character Substitutions
     + Character Deletions
     + Character Insertions)
     / Total Reference Characters
```

Where:
- S = Substitutions
- D = Deletions
- I = Insertions
- N = Number of words in the reference transcription

## Sample Application Output

![Hindi Speech-to-Text Application Output](sample_output_img.png)

Evaluation output files:

```text
results/
├── base_model_predictions.csv
├── finetuned_model_predictions.csv
├── comparison_results.csv
└── evaluation_metrics.json
```

## Project Structure

```text
Hindi-Speech-to-Text-Fine-Tuning/
│
├── audio_samples/
│   ├── common_voice_hi_23795244.mp3
│   ├── common_voice_hi_23795251.mp3
│   ├── common_voice_hi_23796043.mp3
│   └── common_voice_hi_23796046.mp3
│
├── data/
│   ├── train.tsv
│   ├── dev.tsv
│   ├── test.tsv
│   ├── clips/
│   └── processed/
│
├── models/
│   └── finetuned_model/
│
├── results/
│   ├── base_model_predictions.csv
│   ├── finetuned_model_predictions.csv
│   ├── comparison_results.csv
│   └── evaluation_metrics.json
│
├── src/
│   ├── preprocessing.py
│   ├── train.py
│   ├── evaluate.py
│   ├── inference.py
│   └── text_normalizer.py
│
├── static/
│   └── index.html
│
├── app.py
├── main.py
├── pyproject.toml
├── requirements.txt
├── uv.lock
├── LICENSE
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ravinuthala-Venkata-Siva-Prasad/Hindi-Speech-to-Text-Fine-Tuning.git

cd Hindi-Speech-to-Text-Fine-Tuning
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Model setup

The fine-tuned model weights are not included in this repository because of their size.

For inference, place the downloaded fine-tuned model files in:

```text
models/finetuned_model/
```

The model directory must contain the required model weights and processor configuration files.

### 5. Run the application

```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open the application:

```text
http://127.0.0.1:8000
```

Health check:

```text
http://127.0.0.1:8000/health
```

## Docker Deployment

The Hindi Speech-to-Text application is containerized using Docker.

### Build Docker Image

```bash
docker build -t hindi-speech-to-text .
```

### Run Docker Container

```bash
docker run -d \
  --name hindi-stt-app \
  -p 8000:8000 \
  -v ./models/finetuned_model:/app/models/finetuned_model \
  hindi-speech-to-text
```

### Access Application

- Application: http://localhost:8000
- Health Check: http://localhost:8000/health

### Verify Container

```bash
docker ps
docker logs hindi-stt-app
```

The application successfully starts inside the Docker container, loads the fine-tuned Whisper model, and processes audio transcription requests.

## How to Use

1. Open the web application.
2. Upload a Hindi audio file.
3. Click the Transcribe button.
4. The application processes the audio.
5. View the generated Hindi transcription.
6. Copy the transcription if required.

Supported audio formats include WAV, MP3, M4A, FLAC, OGG, and WEBM.

## Future Improvements

- Improve recognition accuracy using additional Hindi speech data.
- Evaluate performance across different accents and recording conditions.
- Improve handling of background noise.
- Optimize inference speed.
- Explore larger Whisper models and additional fine-tuning strategies.

## Conclusion

This project demonstrates the fine-tuning of OpenAI Whisper Small for Hindi speech recognition using Mozilla Common Voice Hindi. The evaluation results show a substantial reduction in WER and CER compared with the base Whisper model. A FastAPI-based web application provides an interface to test Hindi audio transcription.

## Author

**Ravinuthala Venkata Siva Prasad**

- GitHub: https://github.com/Ravinuthala-Venkata-Siva-Prasad
- LinkedIn: https://www.linkedin.com/in/ravinuthala-venkata-siva-prasad/

---

**Project:** Hindi Speech-to-Text Fine-Tuning using Whisper  
**Assignment:** MySivi AI – AI Engineer Intern
