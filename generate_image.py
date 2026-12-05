#!/usr/bin/env python3
"""Local generator for the make.fun entry image.

Run once locally:  python3 generate_image.py
Writes image.png (1024x1024, PNG) next to this file.
Deterministic: fixed strings, fixed layout, no network, no clock,
no randomness, so re-running produces the same pixels.

The submitted program is main.py, which only copies image.png
to /output/entry.png -- that is the "simplest program" the bounty
brief itself suggests, and it avoids any font/Pillow dependency
inside the grading sandbox.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (15, 27, 45)          # deep navy
CARD = (26, 42, 68)        # lighter navy
CARD_LINE = (48, 74, 110)
YELLOW = (255, 201, 60)
WHITE = (245, 247, 250)
MUTED = (176, 190, 208)
RED = (255, 107, 107)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

STORIES = [
    ("RUSSIA",
     "Blast at Sarov nuclear centre kills five",
     "An explosion at Russia's Sarov nuclear research centre killed "
     "five people; officials said there was no radiation risk."),
    ("SPACE",
     "China tests satellite weapon on a missile",
     "China fired a weapon from an orbiting satellite at a missile in "
     "a first-known test, sources said."),
    ("G20",
     "Putin not expected at Florida G-20",
     "Trump said he does not expect Russia's Putin to attend the "
     "G-20 summit in Florida this month."),
    ("INDIA",
     "Central bank lifts rate to 6%",
     "India's Reserve Bank raised its repo rate by 50 basis points "
     "to 6% to tame inflation."),
    ("KOREA",
     "US approves nuclear submarines for Seoul",
     "South Korea will gain access to nuclear-powered submarines "
     "after US approval."),
    ("DAVOS",
     "Lagarde to lead World Economic Forum",
     "The World Economic Forum named outgoing ECB chief Christine "
     "Lagarde as its new head."),
]


def wrap(draw, text, font, max_width):
    """Greedy word wrap using real pixel widths."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_kicker = ImageFont.truetype(FONT_BOLD, 26)
    f_title = ImageFont.truetype(FONT_BOLD, 78)
    f_date = ImageFont.truetype(FONT_REG, 30)
    f_tag = ImageFont.truetype(FONT_BOLD, 22)
    f_head = ImageFont.truetype(FONT_BOLD, 28)
    f_body = ImageFont.truetype(FONT_REG, 21)
    f_num = ImageFont.truetype(FONT_BOLD, 30)
    f_foot = ImageFont.truetype(FONT_REG, 20)

    # Header
    d.text((48, 42), "THE DAY IN THE WORLD  •  ONE PAGE", font=f_kicker, fill=YELLOW)
    d.text((48, 76), "WORLD NEWS", font=f_title, fill=WHITE)
    d.text((48, 162), "Saturday  •  5 December 2026", font=f_date, fill=MUTED)
    d.rectangle([48, 208, 976, 212], fill=CARD_LINE)

    # Story cards
    y = 228
    card_h, gap = 118, 8
    text_x = 148
    text_w = 976 - 24 - text_x
    for i, (tag, head, body) in enumerate(STORIES, 1):
        d.rounded_rectangle([48, y, 976, y + card_h], radius=14, fill=CARD,
                            outline=CARD_LINE, width=2)
        d.rectangle([48, y + 14, 58, y + card_h - 14], fill=YELLOW)
        # number circle
        cx, cy, r = 102, y + card_h // 2, 26
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=YELLOW, width=3)
        num = str(i)
        nw = d.textlength(num, font=f_num)
        d.text((cx - nw / 2, cy - 20), num, font=f_num, fill=YELLOW)
        # tag + headline + summary (max 2 lines)
        d.text((text_x, y + 10), tag, font=f_tag, fill=YELLOW)
        d.text((text_x, y + 36), head, font=f_head, fill=WHITE)
        lines = wrap(d, body, f_body, text_w)
        ly = y + 68
        for line in lines[:2]:
            d.text((text_x, ly), line, font=f_body, fill=MUTED)
            ly += 25
        y += card_h + gap

    # Footer
    d.text((48, 988), "6 stories reported on 5 December 2026",
           font=f_foot, fill=MUTED)

    img.save("image.png", format="PNG")
    print("wrote image.png", img.size)


if __name__ == "__main__":
    main()
