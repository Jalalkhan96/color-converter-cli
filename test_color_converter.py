import pytest

from color_converter import hex_to_rgb, hsl_to_rgb, main, rgb_to_hex, rgb_to_hsl


def test_hex_to_rgb():
    assert hex_to_rgb("#ff8000") == (255, 128, 0)
    assert hex_to_rgb("000000") == (0, 0, 0)
    assert hex_to_rgb("#f80") == (255, 136, 0)


def test_hex_to_rgb_rejects_invalid():
    with pytest.raises(ValueError):
        hex_to_rgb("#12345")
    with pytest.raises(ValueError):
        hex_to_rgb("#gggggg")


def test_rgb_to_hex():
    assert rgb_to_hex(255, 128, 0) == "#ff8000"
    assert rgb_to_hex(0, 0, 0) == "#000000"


def test_rgb_to_hex_rejects_out_of_range():
    with pytest.raises(ValueError):
        rgb_to_hex(256, 0, 0)
    with pytest.raises(ValueError):
        rgb_to_hex(0, -1, 0)


def test_rgb_hsl_round_trip():
    h, s, lightness = rgb_to_hsl(255, 128, 0)
    assert hsl_to_rgb(h, s, lightness) == (255, 128, 0)


def test_hsl_primary_colours():
    assert hsl_to_rgb(0, 100, 50) == (255, 0, 0)
    assert hsl_to_rgb(120, 100, 50) == (0, 255, 0)
    assert hsl_to_rgb(240, 100, 50) == (0, 0, 255)


def test_cli_hex(capsys):
    assert main(["hex", "#ff8000"]) == 0
    out = capsys.readouterr().out
    assert "HEX: #ff8000" in out
    assert "RGB: rgb(255, 128, 0)" in out


def test_cli_invalid_returns_2(capsys):
    assert main(["hex", "nope"]) == 2
    assert "Error:" in capsys.readouterr().err
