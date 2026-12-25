"""Write the one-line late-again excuse entry to OUTPUT_DIR/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late: my alarm snoozed me this time — it played my own "
    "voice saying 'five more minutes,' and I trusted me completely."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT}) to {path}")


if __name__ == "__main__":
    main()
