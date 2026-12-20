from pathlib import Path

ENTRY = "Thanks for your email. I'm on leave until Monday, my laptop is in a drawer, and the only alerts I'm accepting are from the ice-cream truck."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
