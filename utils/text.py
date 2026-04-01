import re


def clean_text(text: str) -> str:
    return " ".join(text.split()).strip()


def deduplicate_overlap(previous_text: str, current_text: str, min_match_words: int = 2) -> str:
    previous_text = clean_text(previous_text)
    current_text = clean_text(current_text)

    if not previous_text or not current_text:
        return current_text

    prev_words = previous_text.split()
    curr_words = current_text.split()

    max_overlap = min(len(prev_words), len(curr_words))

    for overlap_size in range(max_overlap, min_match_words - 1, -1):
        prev_tail = prev_words[-overlap_size:]
        curr_head = curr_words[:overlap_size]

        if prev_tail == curr_head:
            deduped_words = curr_words[overlap_size:]
            return " ".join(deduped_words).strip()

    return current_text


def split_for_tts(text: str, max_words: int = 7):
    text = clean_text(text)
    if not text:
        return []

    parts = re.split(r"[,.!?;:]+", text)
    result = []

    for part in parts:
        part = clean_text(part)
        if not part:
            continue

        words = part.split()
        if len(words) <= max_words:
            result.append(part)
        else:
            for i in range(0, len(words), max_words):
                chunk = " ".join(words[i:i + max_words]).strip()
                if chunk:
                    result.append(chunk)

    return result