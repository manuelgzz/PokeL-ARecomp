"""Measure the bright seam in the 1280x720 beach capture. Requires Pillow."""
import argparse
from pathlib import Path

from PIL import Image


def count_columns(image):
    # Right half of frame 2463. Count a column once even with multiple peaks.
    pixels = image.convert("L").load()
    return sum(
        any(
            pixels[x, y] - max(pixels[x, y - 1], pixels[x, y + 1]) > 40
            for y in range(656, 667)
        )
        for x in range(640, 1280)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing Vulkan pass PNGs")
    parser.add_argument("--frame", type=int, default=2463)
    args = parser.parse_args()
    found = False
    for path in sorted(args.directory.glob(f"pass_{args.frame}_[0-9][0-9][0-9].png")):
        with Image.open(path) as image:
            if image.size == (1280, 720):
                print(f"{path.name}  {count_columns(image)}/640")
                found = True
    if not found:
        parser.error("No 1280x720 primary passes found for this frame")


if __name__ == "__main__":
    main()
