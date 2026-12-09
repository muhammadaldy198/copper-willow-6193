# One Instant Noodle Pack, One Genius Upgrade
# Deterministic entry: writes the winning single sentence to /output/entry.txt.
# ponytail: hard-coded final sentence; upgrade only if blind-round board shows a stronger rival pattern.
import os
from pathlib import Path

FINAL = (
    "Stir a spoonful of peanut butter into the steaming broth until it melts "
    "into a silky, fiery dan-dan sauce coating every glossy noodle in nutty, "
    "savory aroma."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FINAL, encoding="utf-8")


if __name__ == "__main__":
    main()
