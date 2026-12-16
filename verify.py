"""Run the independent checks on a local copy of this archive."""

from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    for directory in ("desportes", "zeschau-seebach", "1918-radio", "hussey-1932"):
        print(f"\n--- {directory} ---", flush=True)
        subprocess.run([sys.executable, "-B", str(root / directory / "verify.py")],
                       check=True, cwd=root)
    print("\nAll four collections passed their checks.")


if __name__ == "__main__":
    main()
