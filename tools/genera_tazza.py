#!/usr/bin/env python3
"""Generate a colorful mug-wrap artwork with a stylized tabby cat."""

from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

Color = tuple[int, int, int]


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def blend(c1: Color, c2: Color, t: float) -> Color:
    return (
        int(lerp(c1[0], c2[0], t)),
        int(lerp(c1[1], c2[1], t)),
        int(lerp(c1[2], c2[2], t)),
    )


def gradient_background(width: int, height: int) -> Image.Image:
    """Build a vivid diagonal gradient suitable for mug printing."""
    image = Image.new("RGB", (width, height))
    pixels = image.load()

    top_left = (255, 84, 156)   # pink
    top_right = (116, 89, 240)  # violet
    bottom_left = (255, 176, 96)  # peach
    bottom_right = (77, 221, 214)  # aqua

    for y in range(height):
        ty = y / max(height - 1, 1)
        left_mix = blend(top_left, bottom_left, ty)
        right_mix = blend(top_right, bottom_right, ty)

        for x in range(width):
            tx = x / max(width - 1, 1)
            pixels[x, y] = blend(left_mix, right_mix, tx)

    return image.convert("RGBA")


def draw_paw(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, color: tuple[int, int, int, int]) -> None:
    pad = size
    draw.ellipse(
        (x - int(pad * 0.52), y - int(pad * 0.15), x + int(pad * 0.52), y + int(pad * 0.82)),
        fill=color,
    )
    toes = (
        (-0.52, -0.40, 0.18),
        (-0.18, -0.62, 0.16),
        (0.18, -0.62, 0.16),
        (0.52, -0.40, 0.18),
    )
    for dx, dy, rs in toes:
        toe_r = int(size * rs)
        tx = x + int(dx * pad)
        ty = y + int(dy * pad)
        draw.ellipse((tx - toe_r, ty - toe_r, tx + toe_r, ty + toe_r), fill=color)


def draw_flower(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    radius: int,
    petals: int,
    palette: list[Color],
    rng: random.Random,
) -> None:
    for i in range(petals):
        angle = (2 * math.pi * i / petals) + rng.uniform(-0.1, 0.1)
        px = cx + int(math.cos(angle) * radius * 0.82)
        py = cy + int(math.sin(angle) * radius * 0.82)
        pr = int(radius * rng.uniform(0.48, 0.64))
        color = palette[i % len(palette)] + (rng.randint(175, 235),)
        draw.ellipse((px - pr, py - pr, px + pr, py + pr), fill=color)

    core_r = int(radius * 0.45)
    draw.ellipse(
        (cx - core_r, cy - core_r, cx + core_r, cy + core_r),
        fill=(255, 245, 248, 235),
    )
    core2_r = int(radius * 0.22)
    draw.ellipse(
        (cx - core2_r, cy - core2_r, cx + core2_r, cy + core2_r),
        fill=(247, 185, 204, 255),
    )


def draw_cat(draw: ImageDraw.ImageDraw, width: int, height: int) -> None:
    cx = width // 2
    cy = int(height * 0.60)

    body_w = int(height * 0.36)
    body_h = int(height * 0.50)

    body = (cx - body_w // 2, cy - body_h // 2 + 86, cx + body_w // 2, cy + body_h // 2 + 86)
    draw.ellipse(body, fill=(139, 103, 78, 255))

    chest = (cx - int(body_w * 0.16), cy + 20, cx + int(body_w * 0.16), cy + int(body_h * 0.35))
    draw.ellipse(chest, fill=(236, 223, 206, 255))

    head_r = int(height * 0.16)
    head_cy = cy - int(body_h * 0.20)
    head = (cx - head_r, head_cy - head_r, cx + head_r, head_cy + head_r)
    draw.ellipse(head, fill=(150, 111, 83, 255))

    # Ears.
    left_ear = [
        (cx - int(head_r * 0.68), head_cy - int(head_r * 0.06)),
        (cx - int(head_r * 0.32), head_cy - int(head_r * 1.14)),
        (cx - int(head_r * 0.02), head_cy - int(head_r * 0.10)),
    ]
    right_ear = [
        (cx + int(head_r * 0.68), head_cy - int(head_r * 0.06)),
        (cx + int(head_r * 0.32), head_cy - int(head_r * 1.14)),
        (cx + int(head_r * 0.02), head_cy - int(head_r * 0.10)),
    ]
    draw.polygon(left_ear, fill=(140, 102, 77, 255))
    draw.polygon(right_ear, fill=(140, 102, 77, 255))

    inner_left = [
        (cx - int(head_r * 0.51), head_cy - int(head_r * 0.19)),
        (cx - int(head_r * 0.33), head_cy - int(head_r * 0.82)),
        (cx - int(head_r * 0.13), head_cy - int(head_r * 0.19)),
    ]
    inner_right = [
        (cx + int(head_r * 0.51), head_cy - int(head_r * 0.19)),
        (cx + int(head_r * 0.33), head_cy - int(head_r * 0.82)),
        (cx + int(head_r * 0.13), head_cy - int(head_r * 0.19)),
    ]
    draw.polygon(inner_left, fill=(227, 180, 182, 255))
    draw.polygon(inner_right, fill=(227, 180, 182, 255))

    # Muzzle.
    muzzle_r = int(head_r * 0.34)
    draw.ellipse(
        (cx - int(muzzle_r * 1.15), head_cy + int(head_r * 0.15), cx, head_cy + int(head_r * 0.86)),
        fill=(245, 236, 227, 255),
    )
    draw.ellipse(
        (cx, head_cy + int(head_r * 0.15), cx + int(muzzle_r * 1.15), head_cy + int(head_r * 0.86)),
        fill=(245, 236, 227, 255),
    )

    # Eyes.
    eye_w = int(head_r * 0.60)
    eye_h = int(head_r * 0.28)
    left_eye = (
        cx - int(head_r * 0.83),
        head_cy - int(head_r * 0.10),
        cx - int(head_r * 0.20),
        head_cy + eye_h,
    )
    right_eye = (
        cx + int(head_r * 0.20),
        head_cy - int(head_r * 0.10),
        cx + int(head_r * 0.83),
        head_cy + eye_h,
    )
    draw.ellipse(left_eye, fill=(176, 218, 166, 255))
    draw.ellipse(right_eye, fill=(176, 218, 166, 255))

    pupil_w = int(eye_w * 0.11)
    pupil_h = int(eye_h * 0.95)
    lp_cx = (left_eye[0] + left_eye[2]) // 2
    rp_cx = (right_eye[0] + right_eye[2]) // 2
    p_y1 = head_cy - int(head_r * 0.06)
    p_y2 = p_y1 + pupil_h
    draw.rounded_rectangle((lp_cx - pupil_w, p_y1, lp_cx + pupil_w, p_y2), radius=3, fill=(26, 44, 30, 255))
    draw.rounded_rectangle((rp_cx - pupil_w, p_y1, rp_cx + pupil_w, p_y2), radius=3, fill=(26, 44, 30, 255))

    # Nose and mouth.
    nose = [
        (cx, head_cy + int(head_r * 0.28)),
        (cx - int(head_r * 0.10), head_cy + int(head_r * 0.40)),
        (cx + int(head_r * 0.10), head_cy + int(head_r * 0.40)),
    ]
    draw.polygon(nose, fill=(203, 132, 137, 255))
    draw.line(
        (
            cx,
            head_cy + int(head_r * 0.40),
            cx,
            head_cy + int(head_r * 0.50),
        ),
        fill=(88, 58, 55, 255),
        width=3,
    )
    draw.line(
        (
            cx,
            head_cy + int(head_r * 0.50),
            cx - int(head_r * 0.11),
            head_cy + int(head_r * 0.60),
        ),
        fill=(88, 58, 55, 255),
        width=3,
    )
    draw.line(
        (
            cx,
            head_cy + int(head_r * 0.50),
            cx + int(head_r * 0.11),
            head_cy + int(head_r * 0.60),
        ),
        fill=(88, 58, 55, 255),
        width=3,
    )

    # Whiskers.
    whisker_color = (242, 242, 242, 215)
    for offset in (-18, 2, 22):
        y = head_cy + int(head_r * 0.38) + offset
        draw.line((cx - int(head_r * 0.10), y, cx - int(head_r * 1.05), y - 16), fill=whisker_color, width=3)
        draw.line((cx + int(head_r * 0.10), y, cx + int(head_r * 1.05), y - 16), fill=whisker_color, width=3)

    # Tabby stripes on head.
    stripe_color = (86, 66, 52, 225)
    draw.line(
        (cx, head_cy - int(head_r * 0.90), cx, head_cy - int(head_r * 0.28)),
        fill=stripe_color,
        width=7,
    )
    draw.line(
        (
            cx - int(head_r * 0.29),
            head_cy - int(head_r * 0.82),
            cx - int(head_r * 0.10),
            head_cy - int(head_r * 0.36),
        ),
        fill=stripe_color,
        width=6,
    )
    draw.line(
        (
            cx + int(head_r * 0.29),
            head_cy - int(head_r * 0.82),
            cx + int(head_r * 0.10),
            head_cy - int(head_r * 0.36),
        ),
        fill=stripe_color,
        width=6,
    )

    # Front paws.
    paw_w = int(body_w * 0.18)
    paw_h = int(body_h * 0.27)
    left_paw = (cx - int(body_w * 0.25), cy + int(body_h * 0.16), cx - int(body_w * 0.09), cy + int(body_h * 0.16) + paw_h)
    right_paw = (cx + int(body_w * 0.09), cy + int(body_h * 0.16), cx + int(body_w * 0.25), cy + int(body_h * 0.16) + paw_h)
    draw.rounded_rectangle(left_paw, radius=int(paw_w * 0.42), fill=(126, 91, 69, 255))
    draw.rounded_rectangle(right_paw, radius=int(paw_w * 0.42), fill=(126, 91, 69, 255))


def build_artwork(width: int, height: int, seed: int) -> Image.Image:
    rng = random.Random(seed)
    canvas = gradient_background(width, height)

    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay, "RGBA")

    # Soft spotlight behind the cat to keep focus in the center.
    spotlight = (
        width // 2 - int(height * 0.43),
        int(height * 0.07),
        width // 2 + int(height * 0.43),
        int(height * 0.97),
    )
    overlay_draw.ellipse(spotlight, fill=(255, 255, 255, 48))

    # Decorative bokeh circles.
    for _ in range(15):
        r = rng.randint(width // 18, width // 6)
        x = rng.randint(-r, width + r)
        y = rng.randint(-r, height + r)
        overlay_draw.ellipse(
            (x - r, y - r, x + r, y + r),
            fill=(255, 255, 255, rng.randint(16, 52)),
        )

    # Paw-print pattern.
    for _ in range(18):
        draw_paw(
            overlay_draw,
            x=rng.randint(90, width - 90),
            y=rng.randint(80, height - 80),
            size=rng.randint(36, 68),
            color=(255, 255, 255, rng.randint(36, 66)),
        )

    flowers = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    flower_draw = ImageDraw.Draw(flowers, "RGBA")
    palette = [(250, 206, 217), (255, 236, 244), (242, 183, 201), (255, 218, 229)]
    flower_specs = [
        (int(width * 0.14), int(height * 0.20), int(height * 0.15), 16),
        (int(width * 0.89), int(height * 0.27), int(height * 0.16), 18),
        (int(width * 0.12), int(height * 0.83), int(height * 0.17), 18),
        (int(width * 0.87), int(height * 0.82), int(height * 0.17), 18),
    ]
    for fx, fy, fr, petals in flower_specs:
        draw_flower(flower_draw, fx, fy, fr, petals, palette, rng)

    cat_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    cat_draw = ImageDraw.Draw(cat_layer, "RGBA")
    draw_cat(cat_draw, width, height)

    # Gentle blur on decorative layers for a print-friendly soft look.
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=2.2))
    flowers = flowers.filter(ImageFilter.GaussianBlur(radius=0.7))

    art = Image.alpha_composite(canvas, overlay)
    art = Image.alpha_composite(art, flowers)
    art = Image.alpha_composite(art, cat_layer)
    return art.convert("RGB")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate colorful cat mug artwork.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("assets/tazza/tazza_gatto_sfondo_colorato.png"),
        help="Output PNG path.",
    )
    parser.add_argument("--width", type=int, default=2700, help="Output width in pixels.")
    parser.add_argument("--height", type=int, default=1120, help="Output height in pixels.")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducible details.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    artwork = build_artwork(args.width, args.height, args.seed)
    artwork.save(args.output, format="PNG", dpi=(300, 300), optimize=True)
    print(f"Created: {args.output} ({args.width}x{args.height}px at 300 DPI)")


if __name__ == "__main__":
    main()
