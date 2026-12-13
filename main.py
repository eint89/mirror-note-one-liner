"""Write one bathroom-mirror note to /output/entry.txt.

The note is a small morning confession: specific, warm, and readable
at a glance while someone is half awake and holding a toothbrush.
"""

from pathlib import Path

NOTE = (
    "Morning. Confession: I ate your leftover pizza — it looked at me "
    "first. Sorry, love you, eggs are in the fridge."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
