"""One-sentence dev horror entry: a green deploy, an emptied database, worthless backups."""

import os

ENTRY_LINE = "The Friday deploy went green, so nobody noticed until Monday that the migration had emptied the production database — or that the nightly backups had backed up the test database for a year."


def render_line() -> str:
    """Return the horror sentence with its trailing newline attached."""
    return ENTRY_LINE + "\n"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render_line())


if __name__ == "__main__":
    main()
