"""Tool: cut a long story into small parts."""


def segment(text: str, max_chars: int = 3000) -> list[str]:
    """Join paragraphs into parts of at most max_chars characters."""
    parts: list[str] = []
    current = ""
    for paragraph in text.split("\n\n"):
        paragraph = paragraph.strip()
        if current and len(current) + len(paragraph) + 2 > max_chars:
            parts.append(current)
            current = ""
        while len(paragraph) > max_chars:  # one very long paragraph
            cut = paragraph.rfind(" ", 0, max_chars)
            cut = cut if cut > 0 else max_chars
            parts.append(paragraph[:cut])
            paragraph = paragraph[cut:].strip()
        if paragraph:
            current = f"{current}\n\n{paragraph}" if current else paragraph
    if current:
        parts.append(current)
    return parts
