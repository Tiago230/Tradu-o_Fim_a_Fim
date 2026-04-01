from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODELS_DIR = BASE_DIR / "models"
WHISPER_DIR = MODELS_DIR / "whisper"
ARGOS_DIR = MODELS_DIR / "argos"
PIPER_DIR = MODELS_DIR / "piper"
TRANSLATION_DIR = MODELS_DIR / "translation"

TEMP_DIR = BASE_DIR / "temp"
TEMP_CHUNKS_DIR = TEMP_DIR / "chunks"
TEMP_TRANSCRIPTS_DIR = TEMP_DIR / "transcripts"
TEMP_TRANSLATED_DIR = TEMP_DIR / "translated"
TEMP_TTS_AUDIO_DIR = TEMP_DIR / "tts_audio"