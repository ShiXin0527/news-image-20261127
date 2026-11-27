#!/usr/bin/env python3
"""Draw one 1024x1024 image summing up the world news of Friday
27 November 2026. Deterministic: no network, no clock, no randomness.
Needs Pillow for the drawing path; without it, copies the pre-rendered
entry.png this repository holds instead. Both paths write identical bytes.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path("/output") if Path("/output").is_dir() else HERE / "output"
OUT_PATH = OUT_DIR / "entry.png"
BUNDLED = HERE / "entry.png"

W, H = 1024, 1024
BG = (11, 18, 32)
PANEL = (26, 36, 56)
PANEL_EDGE = (43, 56, 82)
CHIP = (35, 48, 74)
WHITE = (255, 255, 255)
BODY = (203, 213, 225)
MUTED = (148, 163, 184)
AMBER = (245, 158, 11)
RED = (239, 68, 68)
GREEN = (34, 197, 94)
BLUE = (96, 165, 250)
PURPLE = (192, 132, 252)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
REGULAR = os.path.join(FONT_DIR, "DejaVuSans.ttf")
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def load(size, bold=False):
    from PIL import ImageFont
    return ImageFont.truetype(BOLD if bold else REGULAR, size)


def wrap(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, start, width, bold=True):
    """Largest bold font size <= start that fits text on one line."""
    size = start
    while size > 20:
        font = load(size, bold=bold)
        if draw.textlength(text, font=font) <= width:
            return font
        size -= 1
    return load(20, bold=bold)


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                           outline=outline, width=width)


def text_block(draw, x, y, lines, font, color, leading):
    for line in lines:
        draw.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def draw_image():
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin

    # Header
    title_font = fit_font(d, "THE WORLD IN ONE PICTURE", 54, W - 2 * mx)
    d.text((mx, 24), "THE WORLD IN ONE PICTURE", font=title_font, fill=WHITE)
    d.text((mx, 92), "FRIDAY  \u2022  27 NOVEMBER 2026",
           font=load(28, bold=True), fill=AMBER)
    d.rectangle([0, 134, W, 138], fill=RED)

    # Lead panel
    lx, ly, lw, lh = mx, 152, W - 2 * mx, 250
    rounded(d, [lx, ly, lx + lw, ly + lh], 14, PANEL)
    rounded(d, [lx, ly, lx + 10, ly + lh], 5, AMBER)
    d.text((lx + 28, ly + 14), "LEAD  \u2022  EUROPE",
           font=load(22, bold=True), fill=AMBER)
    lead_title = "EU budget talks end with \u201czero results\u201d"
    tf = fit_font(d, lead_title, 46, lw - 56)
    d.text((lx + 28, ly + 42), lead_title, font=tf, fill=WHITE)
    lead_body = ("EU leaders failed to agree on the budget after more than "
                 "12 hours of talks, and split over a $49 billion loan to "
                 "Ukraine. 24 states back the loan; it returns in December.")
    body = wrap(d, lead_body, load(21), lw - 56)
    text_block(d, lx + 28, ly + 98, body[:3], load(21), BODY, 28)
    chips = [("12+ hrs", "of talks,\nno deal"),
             ("$49B", "Ukraine loan\nin dispute"),
             ("24", "states back\nthe loan")]
    cw, gap = 290, 16
    cy = ly + 188
    for i, (num, label) in enumerate(chips):
        cx = lx + 28 + i * (cw + gap)
        rounded(d, [cx, cy, cx + cw, cy + 48], 8, CHIP)
        d.text((cx + 16, cy + 8), num, font=load(28, bold=True), fill=AMBER)
        lab_x = cx + 16 + d.textlength(num, font=load(28, bold=True)) + 12
        ly2 = cy + 6
        for part in label.split("\n"):
            d.text((lab_x, ly2), part, font=load(16), fill=MUTED)
            ly2 += 19

    # Four panels, 2 x 2
    panels = [
        ("WAR  \u2022  UKRAINE", RED,
         "Zelenskyy warns of grid attack",
         "Zelenskyy warned of an imminent major Russian attack on "
         "Ukraine's power grid as winter sets in."),
        ("POLITICS  \u2022  NEW ZEALAND", BLUE,
         "NZ coalition one seat short",
         "New Zealand's ruling coalition fell one seat short of a "
         "majority; a new centrist party decides."),
        ("USA  \u2022  TRUMP", AMBER,
         "Trump: GDP figures are \u201cfake\u201d",
         "Trump called the GDP figures \u201cfake\u201d and demanded a probe "
         "of his own Commerce Department."),
        ("MIDDLE EAST  \u2022  RIYADH", GREEN,
         "Saudis down missiles again",
         "Saudi defences shot down missiles targeting Riyadh anew as "
         "Houthis said they attacked two Saudi ports."),
    ]
    pw, ph, pgap = 476, 190, 16
    for i, (kick, color, title, text) in enumerate(panels):
        px = mx + (i % 2) * (pw + pgap)
        py = 418 + (i // 2) * (ph + pgap)
        rounded(d, [px, py, px + pw, py + ph], 14, PANEL)
        d.text((px + 24, py + 16), kick, font=load(19, bold=True), fill=color)
        d.line([px + 24, py + 44, px + pw - 24, py + 44],
               fill=PANEL_EDGE, width=1)
        tfont = fit_font(d, title, 30, pw - 48)
        d.text((px + 24, py + 54), title, font=tfont, fill=WHITE)
        lines = wrap(d, text, load(19), pw - 48)
        text_block(d, px + 24, py + 96, lines[:3], load(19), BODY, 25)

    # Also today
    ax, ay, aw, ah = mx, 830, W - 2 * mx, 122
    rounded(d, [ax, ay, ax + aw, ay + ah], 14, PANEL)
    d.text((ax + 24, ay + 12), "ALSO TODAY",
           font=load(20, bold=True), fill=AMBER)
    also = [
        ("STORM", "US East Coast floods in the Thanksgiving storm; 400 "
                  "flights cancelled."),
        ("LONDON", "Man guilty of attempted murder of 14, 10 of them on a "
                   "London-bound train."),
        ("ARGENTINA", "Argentina banned its central bank from printing "
                      "government money."),
    ]
    by = ay + 42
    for country, item in also:
        d.ellipse([ax + 24, by + 7, ax + 34, by + 17], fill=RED)
        d.text((ax + 44, by), country, font=load(20, bold=True), fill=WHITE)
        cx = ax + 44 + d.textlength(country, font=load(20, bold=True)) + 8
        d.text((cx, by), "\u2014 " + item, font=load(20), fill=BODY)
        by += 26

    # Footer
    d.text((mx, 964), "Sources: AP  \u2022  Reuters  \u2022  AFP  \u2022  Arab News  \u2014  27 Nov 2026",
           font=load(17), fill=MUTED)
    d.text((mx, 988), "One image. One day. The world, 27 November 2026.",
           font=load(17), fill=MUTED)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PATH, format="PNG")
    return OUT_PATH


def main():
    try:
        import PIL  # noqa: F401
    except ImportError:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(BUNDLED, OUT_PATH)
        return
    draw_image()


if __name__ == "__main__":
    main()
