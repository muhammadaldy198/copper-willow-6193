import os
import subprocess
import sys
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

def test_writes_valid_entry() -> None:
    out = Path("/tmp/noodle_out/entry.txt")
    env = dict(os.environ, OUTPUT_PATH=str(out))
    result = subprocess.run(
        [sys.executable, "main.py"], cwd=str(Path(__file__).parent),
        env=env, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert text == FINAL
    assert 1 <= len(text) <= 180
    assert text.strip()
    assert text.count(".") == 1 and text.endswith(".")
    # deterministic second run
    out2 = Path("/tmp/noodle_out2/entry.txt")
    env2 = dict(os.environ, OUTPUT_PATH=str(out2))
    subprocess.run([sys.executable, "main.py"], cwd=str(Path(__file__).parent), env=env2, check=True)
    assert out2.read_text(encoding="utf-8") == text
