#!/usr/bin/env python3
"""The last cookie vanished in the name of science."""
import os
from pathlib import Path

FINDING = "I was conducting a taste test, and the verdict was unanimous: delicious, and gone."
LIMIT = 120


def check_finding(text):
    """Findings must exist, fit, stay singular, end dotted."""
    if text.strip() == "":
        raise ValueError("finding is empty")
    if len(text) > LIMIT:
        raise ValueError("finding exceeds the limit")
    if "\n" in text or "\r" in text:
        raise ValueError("finding must be one line")
    if not text.endswith("."):
        raise ValueError("finding must end with a period")


def lab_dir():
    """Where the lab report (entry.txt) should be filed."""
    chosen = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen or "/output")


def report():
    check_finding(FINDING)
    folder = lab_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(FINDING + "\n", encoding="utf-8")
    print(FINDING)


if __name__ == "__main__":
    report()
