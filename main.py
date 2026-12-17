"""A house cat's one-line resignation letter, for a make.fun bounty."""
import os

ENTRY = (
    "I resign: the 6 a.m. yowling was overtime, the litter box was "
    "management, and my salary is still called treats."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
