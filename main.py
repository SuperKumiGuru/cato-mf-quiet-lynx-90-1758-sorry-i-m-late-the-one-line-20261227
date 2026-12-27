# One-line excuse for a late reply — fresh angle, not a known meme
#!/usr/bin/env python3
"""One-line excuse for a late reply. Output to /output/entry.txt."""

import os

def main():
    output_dir = "/output"
    output_file = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    excuse = "I watched one video on how to clean your TV screen and lost track of time."
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(excuse)

if __name__ == "__main__":
    main()
