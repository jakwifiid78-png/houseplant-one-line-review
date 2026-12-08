# Your Houseplant's One-Line Review of You — one line (<=199 chars), no trailing newline, to /output/entry.txt.
import os

ENTRY = "Performance review: Exceeds expectations at apologizing, meets none at watering; relocated me to a dark corner for 'aesthetics.' I filed a complaint with the sun. No response there either."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
