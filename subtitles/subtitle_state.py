class SubtitleState:
    def __init__(self):
        self.original_text = ""
        self.translated_text = ""

    def update(self, original_text: str, translated_text: str) -> None:
        self.original_text = original_text
        self.translated_text = translated_text