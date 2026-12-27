# Entry program: writes the router's one-line excuse.
from pathlib import Path

LINE = (
    "99% delivered. The final 1% requires a Premium subscription. Thank you for understanding."
)
target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE + "\n", encoding="utf-8")
