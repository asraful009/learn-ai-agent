"""Master: read -> segment -> summarize each part -> combine."""
from pathlib import Path

from .lmm.agent import Agent
from .seg_tool import segment
from .tools import read_text


def summarize_story(path: str) -> str:
    if not Path(path).is_file():
        return f"Error: file not found: {path}"

    print("[1] read_tool")
    story = read_text(path)

    print("[2] seg_tool")
    parts = segment(story)
    if not parts:
        return "Error: the file is empty."

    summarizer = Agent("You summarize one part of a story in 3 to 5 sentences. "
                       "Keep names and events. Add nothing new.")
    summaries: list[str] = []
    for number, part in enumerate(parts, start=1):
        print(f"[3] summary agent: part {number}/{len(parts)}")
        summaries.append(summarizer.ask("Summarize this part.", data=part))

    print("[4] combine agent")
    combiner = Agent("You join part summaries, in order, into one clear "
                     "story summary. Do not invent events.")
    return combiner.ask("Write the final summary.", data="\n\n".join(summaries))
