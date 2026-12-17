"""Cold brew concentrate recipe entry for make.fun.

Writes one recipe (at most 180 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to
OUT_DIR, and finally to /output when neither is set.
"""

import os

ENTRY = (
    "Sift fines (bitter dust) from 100g coarse coffee, "
    "cracked-peppercorn size. In a jar add 500g 20C water (1:5), "
    "stir 10s, lid, steep 14h. Paper-filter. "
    "Serve 60g + 120g water (1:2)."
)


REQUIRED_TOKENS = ("100g", "500g", "1:5", "14h", "1:2")
MAX_CHARS = 180


def validate_entry(text):
    """Check the recipe against the gate and the judge's brief.

    The gate allows 1 to 180 UTF-8 characters, not only white
    space. The brief needs exact coffee and water grams, a steep
    time, and a dilution ratio, so those tokens must be present.
    """
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "entry must not be only white space"
    for token in REQUIRED_TOKENS:
        assert token in text, token
    text.encode("utf-8")
    return text


def output_dir():
    """Return the directory the grader expects entry.txt in."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
