import os

TEXT = "Sorry I'm late; my neighbor's goat escaped into my stairwell, and honestly it had right of way."
assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT
# Gate: one line, sayable to a manager, escaped goat with right of way as the twist.
# Construction notes:
# - Starts with a plain apology, so it could really be said out loud.
# - A neighbor's goat is specific enough to picture in a stairwell.
# - Right of way is traffic language, absurd when applied to livestock.
# - "Honestly" sells the speaker as someone who yielded politely.
# - The delay is nobody's fault, which is what a good excuse needs.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
