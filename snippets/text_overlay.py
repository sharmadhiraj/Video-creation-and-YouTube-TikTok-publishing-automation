"""Draw any text on a 1080x1920 PNG: auto font size, word wrap, dim layer, small credit line, brand name."""
from PIL import Image, ImageDraw, ImageFont

CANVAS = (1080, 1920)
PADDING = 120
FONT = "assets/font.ttf"


def font_size_for(char_count):
    return 100 if char_count < 60 else 80 if char_count < 100 else 64 if char_count < 150 else 56


def wrap(text, font, max_width):
    ruler = ImageDraw.Draw(Image.new("RGB", (0, 0)))
    lines, line = [], ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if ruler.textlength(candidate, font=font) <= max_width:
            line = candidate
        else:
            lines.append(line)
            line = word
    return "\n".join([*lines, line])


def render_overlay(text, credit, brand, out="overlay.png"):
    image = Image.new("RGBA", CANVAS, (0, 0, 0, 120))  # translucent black keeps any footage readable
    draw = ImageDraw.Draw(image)
    cx = CANVAS[0] // 2

    font = ImageFont.truetype(FONT, font_size_for(len(text)))
    body = wrap(text, font, CANVAS[0] - 2 * PADDING)
    _, top, _, bottom = draw.multiline_textbbox((0, 0), body, font=font, spacing=12)
    y = (CANVAS[1] - (bottom - top)) // 2 - 20

    draw.multiline_text((cx, y), body, font=font, fill=(255, 215, 0), align="center", spacing=12, anchor="ma")
    small = ImageFont.truetype(FONT, 48)
    draw.text((cx, y + (bottom - top) + 96), credit, font=small, fill="white", anchor="ma")
    draw.text((cx, PADDING / 2), brand, font=small, fill=(255, 110, 0), anchor="ma")
    image.save(out)


if __name__ == "__main__":
    render_overlay("Octopuses have three hearts and blue blood.", "Fun fact", "My Channel")
