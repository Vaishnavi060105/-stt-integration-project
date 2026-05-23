import whisper

model = whisper.load_model("base")

def transcribe_audio(file_path: str) -> str:
    try:
        result = model.transcribe(file_path)
        return result["text"]
    except Exception as e:
        print("Error:", e)
        return None