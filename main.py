"""A one-sentence developer horror story: a green Friday deploy hides a migration that emptied production, and the twist is that a year of nightly backups faithfully protected only the test database. Gate check: the line is a single sentence of 1-200 characters. The program is deterministic: every run writes exactly the same bytes.
"""

from os import environ
from pathlib import Path

_ENTRY_PARTS = (
    'The Friday deploy went green, so nobody noticed until Monday that the migration had emptied th',
    'e production database — or that the nightly backups had backed up the test database for a year.',
)
ENTRY_LINE = "".join(_ENTRY_PARTS)


def write_entry() -> Path:
    folder = Path(environ.get("ENTRY_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    return target


write_entry()
