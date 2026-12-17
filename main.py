"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line, at most 25 words, to
/output/entry.txt: six years of professional ignoring, affection
on demand, and dinner eleven minutes late. Deterministic,
standard library only.
"""
import os

LINE = (
    "I hereby resign: after six years of ignoring you "
    "professionally, you still expect affection on demand — and "
    "dinner was eleven minutes late."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 200, len(text)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE == LINE.strip() and "  " not in LINE
    assert LINE.count(".") == 1 and LINE.endswith("late.")
    for need in ("hereby resign", "eleven minutes late"):
        assert need in LINE, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars {len(LINE.split())} words")


if __name__ == "__main__":
    main()
