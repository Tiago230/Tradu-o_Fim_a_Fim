from __future__ import annotations

import wave
from pathlib import Path

import pyaudiowpatch as pyaudio

from audio.devices import find_loopback_device_by_name
from config.constants import CAPTURE_DEVICE_NAME


def record_system_audio_to_wav(output_path: str, duration_sec: int = 4) -> str:
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    device_info = find_loopback_device_by_name(CAPTURE_DEVICE_NAME)
    if device_info is None:
        raise RuntimeError(
            f"Nenhum dispositivo loopback encontrado para: {CAPTURE_DEVICE_NAME}"
        )

    chunk_size = 1024
    sample_rate = int(device_info["defaultSampleRate"])
    channels = min(2, int(device_info["maxInputChannels"])) or 2
    audio_format = pyaudio.paInt16

    frames = []

    with pyaudio.PyAudio() as p:
        stream = p.open(
            format=audio_format,
            channels=channels,
            rate=sample_rate,
            input=True,
            input_device_index=device_info["index"],
            frames_per_buffer=chunk_size,
        )

        total_chunks = int(sample_rate / chunk_size * duration_sec)

        for _ in range(total_chunks):
            data = stream.read(chunk_size, exception_on_overflow=False)
            frames.append(data)

        stream.stop_stream()
        stream.close()

        sample_width = p.get_sample_size(audio_format)

    with wave.open(str(output_file), "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(sample_width)
        wf.setframerate(sample_rate)
        wf.writeframes(b"".join(frames))

    return str(output_file)