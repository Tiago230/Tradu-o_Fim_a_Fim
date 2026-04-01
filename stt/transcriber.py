from __future__ import annotations

from faster_whisper import WhisperModel


class LocalTranscriber:
    def __init__(self, model_size: str = "small", compute_type: str = "int8"):
        self.model = WhisperModel(
            model_size,
            device="cpu",
            compute_type=compute_type
        )

    def transcribe(self, audio_path: str) -> dict:
        segments, info = self.model.transcribe(
            audio_path,
            language="en",
            vad_filter=True,
            beam_size=1
        )

        text_parts = []
        detailed_segments = []

        for seg in segments:
            seg_text = seg.text.strip()
            if seg_text:
                text_parts.append(seg_text)
                detailed_segments.append({
                    "start": seg.start,
                    "end": seg.end,
                    "text": seg_text
                })

        return {
            "language": getattr(info, "language", "en"),
            "duration": getattr(info, "duration", None),
            "text": " ".join(text_parts).strip(),
            "segments": detailed_segments
        }