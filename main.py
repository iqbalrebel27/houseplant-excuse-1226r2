import os

LINE = "I died because your brother Marcus let his robot vacuum suck up my soil, and it still rolls back every morning for seconds."


def main():
    # Gate check: exactly one line, one sentence, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
