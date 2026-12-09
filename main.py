"""Noodle upgrade: bloomed chili-garlic oil, jammy egg, lime, peanuts (1-180 chars)."""
import os

ENTRY = "Bloom the seasoning oil with grated garlic and chili crisp, then finish the noodles with a jammy egg, lime, and crushed peanuts."
LIMIT = 180
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
