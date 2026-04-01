import sounddevice as sd
import soundfile as sf

from audio.devices import find_output_device_by_name
from config.constants import TTS_OUTPUT_DEVICE_NAME


def play_wav_blocking(file_path: str) -> None:
    output_device = find_output_device_by_name(TTS_OUTPUT_DEVICE_NAME)

    if output_device is None:
        raise RuntimeError(
            f"Dispositivo de saída não encontrado: {TTS_OUTPUT_DEVICE_NAME}"
        )

    data, samplerate = sf.read(file_path, dtype="float32")
    sd.play(data, samplerate, device=output_device["index"])
    sd.wait()