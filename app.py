
import os
import shutil
import tempfile

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from src.inference import HindiSpeechRecognizer


app = FastAPI(
    title="Hindi Speech-to-Text API",
    description="Hindi speech recognition using fine-tuned Whisper",
    version="1.0.0"
)

recognizer = None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

ALLOWED_EXTENSIONS = {
    ".wav", ".mp3", ".m4a", ".flac", ".ogg", ".webm"
}


@app.on_event("startup")
def load_model():
    global recognizer

    recognizer = HindiSpeechRecognizer(
        model_path=os.path.join(
            BASE_DIR,
            "models",
            "finetuned_model"
        )
    )


@app.get("/")
def home():
    return FileResponse(
        os.path.join(STATIC_DIR, "index.html")
    )


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": recognizer is not None
    }


@app.post("/api/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):

    if recognizer is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    extension = os.path.splitext(file.filename or "")[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported audio format"
        )

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temporary_file:

            temporary_path = temporary_file.name

            shutil.copyfileobj(
                file.file,
                temporary_file
            )

        transcription = recognizer.transcribe(
            temporary_path
        )

        return {
            "filename": file.filename,
            "language": "Hindi",
            "transcription": transcription
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        if temporary_path and os.path.exists(temporary_path):
            os.remove(temporary_path)

        await file.close()


app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)
