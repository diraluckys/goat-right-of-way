import os

TEXT = "Sorry I'm late; my neighbor's goat escaped into my stairwell, and honestly it had right of way."
assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT
# Gate: one line, sayable to a manager, escaped goat with right of way as the twist.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
