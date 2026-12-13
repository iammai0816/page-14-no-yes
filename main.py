from pathlib import Path

LINE = "We're 'a family' over Friday pizza, but when my actual family needed one day from me, you replied with the PTO policy PDF, page 14 highlighted, and no yes."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE and LINE.encode("utf-8").decode("utf-8") == LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
