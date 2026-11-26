#!/usr/bin/env python3
"""Rejected Olympic Sports — writes one funny single-line sport the Olympics turned down."""
import os

LINE = "Synchronised Eye-Rolling: teams of four are scored on the speed, height and synchronicity of their collective eye-roll as the Olympic flame is lit."

def main():
    # The gate allows 1-200 characters; fail loudly instead of shipping an invalid line.
    assert 1 <= len(LINE) <= 200, f"entry line is {len(LINE)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
