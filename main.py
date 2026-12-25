"""Numb While the AIs Negotiate — one-line world prediction for 2030.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output), mode 0644.
"""

import os

LINE = (
    "In 2030, you'll sit numb with your mouth open while your dentist's AI "
    "negotiates with your insurer's AI, and both will agree the expensive "
    "tooth was your fault."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "entry.txt")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_file, 0o644)


if __name__ == "__main__":
    main()
