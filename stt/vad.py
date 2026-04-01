def has_speech(transcription_result: dict) -> bool:
    text = transcription_result.get("text", "").strip()
    return bool(text)