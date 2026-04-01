def format_subtitle(text: str, max_len: int = 90) -> str:
    text = text.strip()
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."