# color-converter-cli

Convert colours between HEX, RGB and HSL. Zero-dependency Python 3.10+.

## Usage

```bash
python3 color_converter.py hex '#ff8000'
python3 color_converter.py rgb 255 128 0
python3 color_converter.py hsl 30 100 50
```

Each command prints the colour in all three formats:

```text
HEX: #ff8000
RGB: rgb(255, 128, 0)
HSL: hsl(30.12, 100%, 50%)
```

## Library use

```python
from color_converter import hex_to_rgb, rgb_to_hex, rgb_to_hsl, hsl_to_rgb

hex_to_rgb("#ff8000")        # (255, 128, 0)
rgb_to_hex(255, 128, 0)      # '#ff8000'
rgb_to_hsl(255, 128, 0)      # (30.12, 100.0, 50.0)
hsl_to_rgb(0, 100, 50)       # (255, 0, 0)
```

Invalid input raises `ValueError`; the CLI reports it and exits with code 2.

## Tests

```bash
python3 -m pytest -q
```

## License

MIT — see [LICENSE](LICENSE).
