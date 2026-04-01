from audio.capture_system import record_system_audio_to_wav
from audio.chunk_buffer import next_chunk_path
from pipeline.queues import audio_queue
from config.constants import CHUNK_DURATION_SEC


def capture_worker():
    print("[CAPTURE] Thread iniciada")

    chunk_index = 0

    while True:
        chunk_path = next_chunk_path()

        record_system_audio_to_wav(
            chunk_path,
            duration_sec=CHUNK_DURATION_SEC
        )

        audio_queue.put({
            "index": chunk_index,
            "path": chunk_path
        })

        chunk_index += 1