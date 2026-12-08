LINE = "I’m not a robot — I just click every traffic light like it’s a memory test and still fail the one with the bicycle."

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
