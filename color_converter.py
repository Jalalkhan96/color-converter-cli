"""Convert colours between HEX, RGB and HSL.

Zero-dependency Python utility with a small command-line interface.

Examples:
    python3 color_converter.py hex '#ff8000'
    python3 color_converter.py rgb 255 128 0
    python3 color_converter.py hsl 30 100 50
"""

from __future__ import annotations

import argparse
import colorsys
import sys


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    """Convert '#rrggbb' (or 'rrggbb' / '#rgb') to an (r, g, b) tuple."""
    text = value.strip().lstrip("#")
    if len(text) == 3:
        text = "".join(ch * 2 for ch in text)
    if len(text) != 6:
        raise ValueError(f"Invalid hex colour: {value!r}")
    try:
        number = int(text, 16)
    except ValueError:
        raise ValueError(f"Invalid hex colour: {value!r}") from None
    return (number >> 16) & 0xFF, (number >> 8) & 0xFF, number & 0xFF


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert an (r, g, b) colour to '#rrggbb'."""
    for channel in (r, g, b):
        if not isinstance(channel, int) or not 0 <= channel <= 255:
            raise ValueError(f"RGB channels must be integers 0-255, got {channel!r}")
    return f"#{r:02x}{g:02x}{b:02x}"


def rgb_to_hsl(r: int, g: int, b: int) -> tuple[float, float, float]:
    """Convert RGB to HSL: hue 0-360, saturation/lightness 0-100."""
    rgb_to_hex(r, g, b)  # validates the channels
    h, lightness, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return round(h * 360, 2), round(s * 100, 2), round(lightness * 100, 2)


def hsl_to_rgb(h: float, s: float, lightness: float) -> tuple[int, int, int]:
    """Convert HSL (hue 0-360, saturation/lightness 0-100) to RGB."""
    if not 0 <= h <= 360:
        raise ValueError(f"Hue must be 0-360, got {h!r}")
    if not 0 <= s <= 100 or not 0 <= lightness <= 100:
        raise ValueError("Saturation and lightness must be 0-100")
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, lightness / 100, s / 100)
    return round(r * 255), round(g * 255), round(b * 255)


def describe_rgb(r: int, g: int, b: int) -> str:
    h, s, lightness = rgb_to_hsl(r, g, b)
    return (
        f"HEX: {rgb_to_hex(r, g, b)}\n"
        f"RGB: rgb({r}, {g}, {b})\n"
        f"HSL: hsl({h:g}, {s:g}%, {lightness:g}%)"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert colours between HEX, RGB and HSL.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_hex = sub.add_parser("hex", help="convert a hex colour, e.g. '#ff8000'")
    p_hex.add_argument("value")

    p_rgb = sub.add_parser("rgb", help="convert RGB channels, e.g. 255 128 0")
    p_rgb.add_argument("channels", nargs=3, type=int)

    p_hsl = sub.add_parser("hsl", help="convert HSL values, e.g. 30 100 50")
    p_hsl.add_argument("values", nargs=3, type=float)

    args = parser.parse_args(argv)
    try:
        if args.command == "hex":
            r, g, b = hex_to_rgb(args.value)
        elif args.command == "rgb":
            r, g, b = args.channels
        else:
            r, g, b = hsl_to_rgb(*args.values)
        print(describe_rgb(r, g, b))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
