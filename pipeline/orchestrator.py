from __future__ import annotations

import os
import threading
from pathlib import Path
from queue import Empty

from pipeline.worker import capture_worker
from pipeline.queues import audio_queue, tts_queue, subtitle_queue

from audio.chunk_buffer import extract_wav_tail, merge_wav_files
from audio.player import play_wav_blocking
from audio.ducking import VolumeDucker
from stt.transcriber import LocalTranscriber
from stt.vad import has_speech
from subtitles.overlay import SubtitleOverlay
from translation.translator import LocalTranslator
from tts.synthesizer import PiperSynthesizer
from utils.logger import log
from utils.text import clean_text, deduplicate_overlap, split_for_tts
from utils.timers import timer
from config.constants import OVERLAP_DURATION_SEC
from config.settings import TEMP_CHUNKS_DIR, TEMP_TTS_AUDIO_DIR


class LiveDubOrchestrator:
    def __init__(self):
        self.transcriber = LocalTranscriber(model_size="base.en", compute_type="int8")
        self.translator = LocalTranslator()
        self.tts = PiperSynthesizer(voice_name="pt_BR-jeff-medium")
        self.overlay = SubtitleOverlay()
        self.ducker = VolumeDucker()

        self.previous_chunk_path = None
        self.previous_original_text = ""
        self.tts_index = 0

    def _safe_delete(self, path: str | None):
        if not path:
            return
        try:
            if os.path.exists(path):
                os.remove(path)
        except Exception as e:
            log(f"Erro ao deletar arquivo {path}: {e}")

    def _build_chunk_with_overlap(self, current_chunk_path: str) -> str:
        if not self.previous_chunk_path or not os.path.exists(self.previous_chunk_path):
            return current_chunk_path

        tail_path = str(Path(TEMP_CHUNKS_DIR) / f"tail_overlap_{threading.get_ident()}.wav")
        merged_path = str(Path(TEMP_CHUNKS_DIR) / f"merged_for_stt_{threading.get_ident()}.wav")

        self._safe_delete(tail_path)
        self._safe_delete(merged_path)

        extract_wav_tail(
            input_path=self.previous_chunk_path,
            output_path=tail_path,
            tail_seconds=OVERLAP_DURATION_SEC
        )

        merge_wav_files(
            first_path=tail_path,
            second_path=current_chunk_path,
            output_path=merged_path
        )

        self._safe_delete(tail_path)
        return merged_path

    def start_capture_thread(self):
        thread = threading.Thread(target=capture_worker, daemon=True)
        thread.start()

    def start_tts_thread(self):
        thread = threading.Thread(target=self.tts_worker, daemon=True)
        thread.start()

    def start_subtitle_poller(self):
        def poll():
            try:
                while True:
                    text = subtitle_queue.get_nowait()
                    self.overlay.set_text(text)
            except Empty:
                pass

            self.overlay.schedule(100, poll)

        self.overlay.schedule(100, poll)

    def tts_worker(self):
        log("[TTS] Thread iniciada")

        while True:
            item = tts_queue.get()
            text_to_speak = item["text"]
            chunk_index = item["index"]

            if not text_to_speak.strip():
                continue

            tts_path = str(Path(TEMP_TTS_AUDIO_DIR) / f"tts_{self.tts_index}.wav")
            self.tts_index += 1

            try:
                with timer(f"TTS chunk {chunk_index}"):
                    self.tts.synthesize_to_wav(text_to_speak, tts_path)

                with timer(f"Playback chunk {chunk_index}"):
                    subtitle_queue.put(text_to_speak)

                    self.ducker.lower(0.18)
                    try:
                        play_wav_blocking(tts_path)
                    finally:
                        self.ducker.restore()

            except Exception as e:
                log(f"[TTS] Erro no chunk {chunk_index}: {e}")
            finally:
                self._safe_delete(tts_path)

    def process_audio_step(self):
        item = audio_queue.get()
        chunk_index = item["index"]
        chunk_path = item["path"]

        stt_input_path = self._build_chunk_with_overlap(chunk_path)

        with timer(f"Transcrição chunk {chunk_index}"):
            result = self.transcriber.transcribe(stt_input_path)

        if stt_input_path != chunk_path:
            self._safe_delete(stt_input_path)

        original_text = clean_text(result.get("text", ""))

        if not has_speech(result):
            log(f"Chunk {chunk_index}: sem fala detectada.")
            self._safe_delete(self.previous_chunk_path)
            self.previous_chunk_path = chunk_path
            return

        deduped_original = deduplicate_overlap(
            previous_text=self.previous_original_text,
            current_text=original_text,
            min_match_words=2
        )
        deduped_original = clean_text(deduped_original)

        if not deduped_original:
            log(f"Chunk {chunk_index}: texto duplicado pelo overlap.")
            self._safe_delete(self.previous_chunk_path)
            self.previous_chunk_path = chunk_path
            self.previous_original_text = original_text
            return

        log(f"Chunk {chunk_index} | Original bruto: {original_text}")
        log(f"Chunk {chunk_index} | Original deduplicado: {deduped_original}")

        with timer(f"Tradução chunk {chunk_index}"):
            translated_text = self.translator.translate(deduped_original)

        texto_final = translated_text if translated_text else deduped_original
        log(f"Chunk {chunk_index} | Traduzido: {texto_final}")

        partes = split_for_tts(texto_final, max_words=12)

        for i, parte in enumerate(partes):
            tts_queue.put({
                "index": f"{chunk_index}.{i}",
                "text": parte
            })

        self._safe_delete(self.previous_chunk_path)
        self.previous_chunk_path = chunk_path
        self.previous_original_text = original_text

    def run(self):
        self.start_capture_thread()
        self.start_tts_thread()
        self.start_subtitle_poller()

        log("Modo paralelo ativado")
        log(f"Overlap ativo: {OVERLAP_DURATION_SEC}s")
        log("Deduplicação textual: ativada")
        log("TTS Piper: ativado em thread separada")
        log("Legenda sincronizada com o TTS em subtrechos")
        log("Pressione Ctrl+C para parar.")

        try:
            while True:
                self.process_audio_step()
                self.overlay.process_events()
        except KeyboardInterrupt:
            log("Encerrando aplicação...")
            self.overlay.close()
            self._safe_delete(self.previous_chunk_path)