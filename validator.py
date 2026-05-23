def validate_transcript(text: str) -> bool:
    if text is None:
        return False
    if text.strip() == "":
        return False
    if len(text) < 3:
        return False
    return True