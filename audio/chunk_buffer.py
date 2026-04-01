from __future__ import annotations

import wave
from pathlib import Path
from datetime import datetime


def next_chunk_path(base_dir: str = "temp/chunks") -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    Path(base_dir).mkdir(parents=True, exist_ok=True)
    return str(Path(base_dir) / f"chunk_{timestamp}.wav")


def extract_wav_tail(input_path: str, output_path: str, tail_seconds: float) -> str:
    with wave.open(input_path, "rb") as wf:
        nchannels = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        framerate = wf.getframerate()
        nframes = wf.getnframes()

        tail_frames = int(tail_seconds * framerate)
        start_frame = max(0, nframes - tail_frames)

        wf.setpos(start_frame)
        frames = wf.readframes(nframes - start_frame)

    with wave.open(output_path, "wb") as out:
        out.setnchannels(nchannels)
        out.setsampwidth(sampwidth)
        out.setframerate(framerate)
        out.writeframes(frames)

    return output_path


def merge_wav_files(first_path: str, second_path: str, output_path: str) -> str:
    with wave.open(first_path, "rb") as wf1, wave.open(second_path, "rb") as wf2:
        params1 = (
            wf1.getnchannels(),
            wf1.getsampwidth(),
            wf1.getframerate(),
        )
        params2 = (
            wf2.getnchannels(),
            wf2.getsampwidth(),
            wf2.getframerate(),
        )

        if params1 != params2:
            raise ValueError("Os WAVs não têm o mesmo formato para merge.")

        frames1 = wf1.readframes(wf1.getnframes())
        frames2 = wf2.readframes(wf2.getnframes())

        with wave.open(output_path, "wb") as out:
            out.setnchannels(wf1.getnchannels())
            out.setsampwidth(wf1.getsampwidth())
            out.setframerate(wf1.getframerate())
            out.writeframes(frames1 + frames2)

    return output_path