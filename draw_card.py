"""Render the Wisp Open golf card (1024x1024) from the hole programs.

Bytes are strokes: fewer is better. Byte counts are read from holes/*.py
so the card always matches the programs in this repository.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
HOLES = [
    ("1", "FizzBuzz", "hole1_fizzbuzz.py"),
    ("2", "Fibonacci", "hole2_fibonacci.py"),
    ("3", "Primes under 100", "hole3_primes.py"),
    ("4", "Collatz steps", "hole4_collatz.py"),
    ("5", "Greatest common divisor", "hole5_gcd.py"),
    ("6", "Factorial", "hole6_factorial.py"),
]
CREAM = (250, 246, 232)
GREEN = (18, 77, 52)
GREEN_D = (11, 54, 36)
GREEN_L = (46, 125, 82)
GOLD = (201, 162, 39)
INK = (32, 38, 34)
MUTED = (110, 118, 108)


def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/{name}", size)


def main():
    rows = []
    for num, name, fn in HOLES:
        size = os.path.getsize(os.path.join(HERE, "holes", fn))
        rows.append((num, name, size))
    total = sum(r[2] for r in rows)

    img = Image.new("RGB", (1024, 1024), CREAM)
    d = ImageDraw.Draw(img)
    serif_b = "dejavu/DejaVuSerif-Bold.ttf"
    sans_b = "dejavu/DejaVuSans-Bold.ttf"
    sans = "dejavu/DejaVuSans.ttf"

    # Header band: deep green with gold rule
    d.rectangle([0, 0, 1024, 218], fill=GREEN_D)
    d.rectangle([0, 218, 1024, 228], fill=GOLD)
    d.text((512, 58), "THE WISP OPEN", font=font(serif_b, 76), fill=CREAM, anchor="mm")
    d.text((512, 128), "official golf card  ·  bytes are strokes", font=font(sans, 30),
           fill=(196, 216, 200), anchor="mm")
    d.text((512, 182), "golfer:  ramadansyah-putra", font=font(sans_b, 34), fill=GOLD, anchor="mm")

    # Score table
    x0, x1, y = 92, 932, 292
    d.text((x0 + 8, y), "HOLE", font=font(sans_b, 28), fill=MUTED)
    d.text((x0 + 130, y), "PROBLEM SOLVED", font=font(sans_b, 28), fill=MUTED)
    d.text((x1 - 8, y), "BYTES", font=font(sans_b, 28), fill=MUTED, anchor="ra")
    y += 52
    d.line([x0, y, x1, y], fill=GOLD, width=3)
    for i, (num, name, size) in enumerate(rows):
        ry = y + 14 + i * 72
        if i % 2 == 0:
            d.rounded_rectangle([x0 - 12, ry - 6, x1 + 12, ry + 62], 14, fill=(240, 234, 214))
        # hole number in a green circle, like a ball marker
        cx, cy = x0 + 34, ry + 28
        d.ellipse([cx - 27, cy - 27, cx + 27, cy + 27], fill=GREEN)
        d.text((cx, cy), num, font=font(sans_b, 34), fill=CREAM, anchor="mm")
        d.text((x0 + 130, cy), name, font=font(sans, 38), fill=INK, anchor="lm")
        d.text((x1 - 8, cy), str(size), font=font(sans_b, 46), fill=GREEN_D, anchor="rm")

    # Total banner
    ty = y + 14 + len(rows) * 72 + 22
    d.rounded_rectangle([x0 - 12, ty, x1 + 12, ty + 92], 18, fill=GREEN)
    d.text((x0 + 28, ty + 46), "TOTAL — 6 holes solved", font=font(sans_b, 36),
           fill=CREAM, anchor="lm")
    d.text((x1 - 20, ty + 46), f"{total} bytes", font=font(sans_b, 52), fill=GOLD, anchor="rm")

    # Fairway stripes + flag at the bottom
    fy = 944
    for i in range(16):
        col = GREEN_L if i % 2 == 0 else GREEN
        d.rectangle([i * 64, fy, (i + 1) * 64, 1024], fill=col)
    d.ellipse([742, 966, 922, 1012], fill=(120, 190, 120))  # green
    d.line([832, 972, 832, 912], fill=CREAM, width=6)
    d.polygon([(832, 912), (888, 926), (832, 942)], fill=(196, 48, 49))
    d.ellipse([820, 964, 844, 976], fill=INK)  # cup
    d.ellipse([700, 982, 724, 1006], fill=(255, 255, 255), outline=MUTED, width=2)  # ball
    d.text((64, 984), "every byte a stroke — fewest wins", font=font(sans, 28),
           fill=CREAM, anchor="lm")

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes; total strokes", total)


if __name__ == "__main__":
    main()
