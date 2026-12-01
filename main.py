"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- a housecat's insincere apology for
knocking a full cup of coffee onto a keyboard -- to /output/entry.txt.

Stdlib only, no network, deterministic: every run writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "I'm sorry your coffee is all over the keyboard, but the cup was in "
    "my sunbeam, the keys were warm enough to knead, and I was not about "
    "to move for a drink I didn't order."
)


def main() -> None:
    # Gate guard: one sentence, 1-200 characters, no trailing newline,
    # so the written file is exactly the judged text and nothing else.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip() == ENTRY and ENTRY.count(".") == 1
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
