
from pathlib import Path
from typing import Any

BASE_DIR = Path("workspace").resolve()
MAX_CHARS = 20_000



def read_text(path: str) -> str:
    """Return the text inside a file in the workspace."""
    file = (BASE_DIR / path).resolve()
    print(f"Reading file: {file}")
    if not file.is_relative_to(BASE_DIR):
        raise ValueError("Access denied: path is outside the workspace")
    if not file.is_file():
        raise ValueError(f"File not found: {path}")
    with file.open(encoding="utf-8") as f:
        text = f.read(MAX_CHARS + 1)
    if len(text) > MAX_CHARS:
        return text[:MAX_CHARS] + "\n[Truncated]"
    return text


SCHEMA : Any = {
    "name": "read_text",
    "description": "Read a UTF-8 text file from the workspace folder.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Path relative to the workspace"}
        },
        "required": ["path"],
    },
}