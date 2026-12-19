"""The Cat's One-Line Resignation Letter.

One formal resignation line, at most 25 words: nine years of
absorbing 2:17 a.m. confessions unpaid, never once asked about
the cat's day. Deterministic, standard library only.
"""
import os

LINE = (
    "I resign as your cat: for nine years I absorbed your "
    "2:17 a.m. confessions unpaid, and you never once asked "
    "about my day."
)


def check(line):
    text = line + "\n"
    assert 1 <= len(text) <= 200, len(text)
    assert len(line.split()) <= 25, len(line.split())
    assert line == line.strip() and "  " not in line
    assert "\n" not in line
    # Formal register up front, sting last, nothing after it.
    assert line.startswith("I resign as your cat:")
    assert line.endswith("asked about my day.")
    for need in ("nine years", "2:17 a.m.", "unpaid", "never once"):
        assert need in line, need
    return text


def main():
    text = check(LINE)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars {len(LINE.split())} words")


if __name__ == "__main__":
    main()
