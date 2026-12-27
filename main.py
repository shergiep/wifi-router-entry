# Entry program: writes the one-line entry.
from pathlib import Path

LINE = (
    "I held 847 MB through your cousin's 3 a.m. game update; at 99% the microwave started and I chose the popcorn."
)
target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE + "\n", encoding="utf-8")
