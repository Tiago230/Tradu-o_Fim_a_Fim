from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from config.settings import PIPER_DIR, TEMP_TTS_AUDIO_DIR


class PiperSynthesizer:
    def __init__(self, voice_name: str = "pt_BR-jeff-medium"):
        self.voice_name = voice_name
        Path(TEMP_TTS_AUDIO_DIR).mkdir(parents=True, exist_ok=True)

    def _find_voice_model(self) -> Path:
        model_path = Path(PIPER_DIR) / f"{self.voice_name}.onnx"
        config_path = Path(PIPER_DIR) / f"{self.voice_name}.onnx.json"

        if not model_path.exists():
            raise FileNotFoundError(
                f"Modelo Piper não encontrado: {model_path}\n"
                f"Baixe a voz com: python -m piper.download_voices {self.voice_name} --data-dir models/piper"
            )

        if not config_path.exists():
            raise FileNotFoundError(
                f"Config da voz Piper não encontrada: {config_path}"
            )

        return model_path

    def synthesize_to_wav(self, text: str, output_path: str) -> str:
        text = text.strip()
        if not text:
            raise ValueError("Texto vazio para TTS.")

        model_path = self._find_voice_model()

        cmd = [
            sys.executable,
            "-m",
            "piper",
            "-m",
            self.voice_name,
            "--data-dir",
            str(PIPER_DIR),
            "-f",
            output_path,
            "--",
            text,
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8"
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"Erro ao executar Piper.\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
            )

        return output_path