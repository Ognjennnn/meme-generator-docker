import base64
import io
import os
import textwrap
from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont, ImageOps

app = Flask(__name__)

FONT_PATH = "Anton.ttf"


def draw_text_block(draw, text, font, img_width, img_height, position="top"):
    if not text:
        return

    text = text.upper()
    avg_char_width = font.getlength("A")
    max_chars = max(10, int((img_width * 0.9) / avg_char_width))
    lines = textwrap.wrap(text, width=max_chars)

    stroke_width = max(2, int(font.size / 15))
    line_heights = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font, stroke_width=stroke_width)
        line_heights.append(bbox[3] - bbox[1])

    line_spacing = int(font.size * 0.2)
    total_height = sum(line_heights) + line_spacing * (len(lines) - 1)
    margin = int(img_height * 0.04)

    if position == "top":
        y = margin
    else:
        y = img_height - total_height - margin

    for line, line_h in zip(lines, line_heights):
        bbox = draw.textbbox((0, 0), line, font=font, stroke_width=stroke_width)
        text_width = bbox[2] - bbox[0]
        x = (img_width - text_width) / 2

        draw.text(
            (x, y),
            line,
            font=font,
            fill="white",
            stroke_width=stroke_width,
            stroke_fill="black",
        )
        y += line_h + line_spacing


def create_meme(image_file, top_text, bottom_text):
    img = Image.open(image_file)
    img = ImageOps.exif_transpose(img).convert("RGB")

    draw = ImageDraw.Draw(img)
    width, height = img.size

    font_size = max(24, int(width * 0.09))
    try:
        font = ImageFont.truetype(FONT_PATH, font_size)
    except OSError:
        font = ImageFont.load_default()

    draw_text_block(draw, top_text, font, width, height, position="top")
    draw_text_block(draw, bottom_text, font, width, height, position="bottom")

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return base64.b64encode(buffer.getvalue()).decode("utf-8")


@app.route("/", methods=["GET", "POST"])
def index():
    meme_image = None

    if request.method == "POST":
        image_file = request.files.get("image")
        top_text = request.form.get("top_text", "").strip()
        bottom_text = request.form.get("bottom_text", "").strip()

        if image_file and image_file.filename != "":
            meme_image = create_meme(image_file, top_text, bottom_text)

    return render_template("index.html", meme_image=meme_image)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)