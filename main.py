#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""
import os

LETTER = """Dear friend,

I know that sick, quiet feeling. The group chat was celebrating, you bought in a rush so you wouldn't be left behind, and now you keep refreshing the price, hoping nobody asks.

Please don't hide in shame. I've sat there, phone in hand, stomach dropped, and it didn't make me foolish forever. It made me a beginner who learned the expensive way.

Here's the one lesson I'd keep: never buy in the same hour you first hear about something. Sleep on it. A chance that can't survive one night's sleep was never yours to take.

You are worth more than one red chart. Come over, bring the screenshot, and we'll look at it together. No lecture, just tea.

With you,
Me
"""


def validate(text: str) -> str:
    if not 1 <= len(text) <= 700 or not text.strip():
        raise ValueError(f"letter length {len(text)} outside gate 1-700")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LETTER))


if __name__ == "__main__":
    main()
