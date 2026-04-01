from __future__ import annotations

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

from config.settings import TRANSLATION_DIR
from translation.language_models import TRANSLATION_MODEL


class LocalTranslator:
    def __init__(self, model_name: str = TRANSLATION_MODEL):
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_name,
            cache_dir=str(TRANSLATION_DIR)
        )
        self.model = AutoModelForSeq2SeqLM.from_pretrained(
            model_name,
            cache_dir=str(TRANSLATION_DIR)
        )

    def translate(self, text: str) -> str:
        text = text.strip()
        if not text:
            return ""

        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            max_length=256
        )

        outputs = self.model.generate(
            **inputs,
            max_length=256
        )

        translated_text = self.tokenizer.decode(
            outputs[0],
            skip_special_tokens=True
        )

        return translated_text.strip()