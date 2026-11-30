"""One-Line Tech Roast: write a single roast line to /output/entry.txt."""

LINE = "Claude: refuses to draft a villain monologue, then writes a 900-word apology for having considered it."


def main():
    # Gate: /output/entry.txt must hold 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "line outside the gate"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
