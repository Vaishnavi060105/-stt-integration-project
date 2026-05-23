from fastapi import FastAPI, UploadFile, File
import shutil
from stt_connector import transcribe_audio
from validator import validate_transcript

app = FastAPI()

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):

    file_location = f"temp_{file.filename}"

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    transcript = transcribe_audio(file_location)
    is_valid = validate_transcript(transcript)

    return {
        "transcript": transcript,
        "valid": is_valid
    }