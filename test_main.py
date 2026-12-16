"""Checks: one line, within the 160-character limit, deterministic."""

import subprocess
import sys

from main import LINE


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 160, len(LINE)
    out1 = subprocess.run([sys.executable, "main.py"], capture_output=True,
                          check=True).stdout
    out2 = subprocess.run([sys.executable, "main.py"], capture_output=True,
                          check=True).stdout
    assert out1 == out2 == (LINE + "\n").encode()
    print("all tests passed")


if __name__ == "__main__":
    main()
