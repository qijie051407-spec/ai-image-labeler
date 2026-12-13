#!/usr/bin/env python3
"""Batch-add an AI-disclosure label to images.

给图片批量添加 AI 标注（如右上角的「Создано ИИ」），
标注大小按图片宽度自动缩放，颜色按背景明暗自动切换黑白并带描边。

Usage:
    python3 label.py photo.jpg
    python3 label.py ./images/ -t "Создано ИИ"
    python3 label.py a.jpg b.png -o ./out --width 0.16
"""

import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    # Windows / macOS fallbacks
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/arial.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
]


def find_font_path():
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return path
    return None


def fit_font(text, target_width, font_path):
    """Find the largest font size whose rendered text fits target_width."""
    draw = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lo, hi = 8, 2000
    best = None
    while lo <= hi:
        mid = (lo + hi) // 2
        font = ImageFont.truetype(font_path, mid) if font_path else ImageFont.load_default()
        bbox = draw.textbbox((0, 0), text, font=font)
        if bbox[2] - bbox[0] <= target_width:
            best = font
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def label_image(img, text="Made with AI", width_ratio=0.16):
    """Return a copy of img with the disclosure label at the top-right."""
    img = img.convert("RGB")
    w, h = img.size
    font = fit_font(text, int(w * width_ratio), find_font_path())

    draw = ImageDraw.Draw(img)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    margin = max(8, int(w * 0.015))
    x = w - tw - margin - bbox[0]
    y = margin - bbox[1]

    # Pick black or white text based on the brightness under the label.
    region = img.crop(
        (max(0, x + bbox[0]), max(0, y + bbox[1]),
         min(w, x + bbox[0] + tw), min(h, y + bbox[1] + th))
    ).convert("L")
    pixels = list(region.getdata())
    avg = sum(pixels) / len(pixels) if pixels else 128
    if avg > 140:
        fill, stroke = (0, 0, 0), (255, 255, 255)
    else:
        fill, stroke = (255, 255, 255), (0, 0, 0)

    stroke_w = max(1, getattr(font, "size", 16) // 12)
    draw.text((x, y), text, font=font, fill=fill,
              stroke_width=stroke_w, stroke_fill=stroke)
    return img


def collect_inputs(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for name in sorted(os.listdir(p)):
                if os.path.splitext(name)[1].lower() in IMAGE_EXTS:
                    files.append(os.path.join(p, name))
        elif os.path.isfile(p):
            files.append(p)
        else:
            print(f"跳过（不存在）: {p}", file=sys.stderr)
    return files


def main():
    parser = argparse.ArgumentParser(
        description="给图片批量添加 AI 标注 / Batch AI-disclosure labeling for images")
    parser.add_argument("inputs", nargs="+", help="图片文件或文件夹")
    parser.add_argument("-t", "--text", default="Made with AI",
                        help="标注文字（默认: Made with AI）")
    parser.add_argument("-o", "--output", default="labeled",
                        help="输出文件夹（默认: labeled）")
    parser.add_argument("--width", type=float, default=0.16,
                        help="标注宽度占图片宽度的比例（默认: 0.16）")
    args = parser.parse_args()

    files = collect_inputs(args.inputs)
    if not files:
        print("没有找到图片。", file=sys.stderr)
        return 1

    os.makedirs(args.output, exist_ok=True)
    done = 0
    for path in files:
        try:
            with Image.open(path) as img:
                out = label_image(img, text=args.text, width_ratio=args.width)
            name = os.path.splitext(os.path.basename(path))[0] + ".jpg"
            out.save(os.path.join(args.output, name), quality=92)
            done += 1
            print(f"✓ {path}")
        except Exception as e:
            print(f"✗ {path}: {e}", file=sys.stderr)
    print(f"完成 {done}/{len(files)} 张，输出在 {args.output}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
