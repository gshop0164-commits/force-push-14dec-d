import os

TEXT = "I force-pushed to main on Friday and hallucinated a backup; please treat the missing commits as a confidence interval."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
