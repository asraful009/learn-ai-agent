
from pathlib import Path

def read_text(path: str) -> str:
  """Tool: return the text inside a file."""
  file = Path(path)
  if not file.is_file():
    return f"Error: file not found: {path}"
  return file.read_text(encoding="utf-8")
