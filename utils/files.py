from pathlib import Path
import shutil

from config.settings import (
    TEMP_DIR,
    TEMP_CHUNKS_DIR,
    TEMP_TRANSCRIPTS_DIR,
    TEMP_TRANSLATED_DIR,
    TEMP_TTS_AUDIO_DIR,
    ARGOS_DIR,
    PIPER_DIR,
    WHISPER_DIR,
    TRANSLATION_DIR,
)


def ensure_directories() -> None:
    directories = [
        TEMP_DIR,
        TEMP_CHUNKS_DIR,
        TEMP_TRANSCRIPTS_DIR,
        TEMP_TRANSLATED_DIR,
        TEMP_TTS_AUDIO_DIR,
        ARGOS_DIR,
        PIPER_DIR,
        WHISPER_DIR,
        TRANSLATION_DIR,
    ]

    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)


def clear_temp_dir() -> None:
    if Path(TEMP_DIR).exists():
        shutil.rmtree(TEMP_DIR, ignore_errors=True)