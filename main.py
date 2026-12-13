from pathlib import Path

LINE = "Funny how we're 'a family' over Friday pizza, but when I needed one day for my actual family, you replied with the PTO policy PDF and no yes."

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE and LINE.strip() == LINE

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
print(LINE)
