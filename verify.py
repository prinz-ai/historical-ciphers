"""Run the independent checks on a local copy of this archive."""

from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    for directory in ("pauncefote-1890", "torcy-1710", "hellen-1756", "clement-1522", "moscow-berlin-1921", "leopold-1680", "hussey-1932", "zeschau-seebach", "desportes", "1918-radio"):
        print(f"\n--- {directory} ---", flush=True)
        subprocess.run([sys.executable, "-B", str(root / directory / "verify.py")],
                       check=True, cwd=root)
    print("\n--- English translations ---", flush=True)
    subprocess.run([sys.executable, "-B", str(root / "translations.py")], check=True, cwd=root)
    print("\nAll archive checks passed.")


if __name__ == "__main__":
    main()
