from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUTS_DIR = PROJECT_ROOT / "inputs"

def read_day_file(day: int) -> str:
    file_path = INPUTS_DIR / f"day{day}.txt"
    return file_path.read_text(encoding="utf-8")
