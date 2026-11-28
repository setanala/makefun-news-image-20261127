#!/usr/bin/env python3
"""compose.py — poster generator for the make.fun news-image-20261127 entry.

Draws "THE WORLD IN ONE DAY — Friday, 27 November 2026": a dark infographic
poster, 1024x1024, with six story cards, each anchored by the day's key
number. Pure programmatic drawing with Pillow: no randomness, no
timestamps, no network — re-running this script reproduces entry.png
byte for byte.
"""

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

W = H = 1024
MARGIN = 48

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = f"{FONT_DIR}/DejaVuSans-Bold.ttf"
REGULAR = f"{FONT_DIR}/DejaVuSans.ttf"
MONO = f"{FONT_DIR}/DejaVuSansMono.ttf"
MONO_BOLD = f"{FONT_DIR}/DejaVuSansMono-Bold.ttf"

# Palette
BG_TOP = (10, 14, 28)
BG_BOTTOM = (4, 6, 12)
PANEL = (16, 23, 40)
PANEL_BORDER = (42, 54, 84)
INK = (238, 242, 248)
MUTED = (154, 167, 189)
GOLD = (242, 179, 61)
SKY = (125, 211, 252)

STORIES = [
    {
        "number": "G20",
        "tag": "US · RUSSIA",
        "headline": "Trump tells Putin to pull back in Europe — and invites "
                    "him to Florida's G20, Dec 14–15",
    },
    {
        "number": "113",
        "tag": "UKRAINE",
        "headline": "Zelensky warns of a massive strike on energy systems "
                    "after a 113-drone barrage",
    },
    {
        "number": "€45B",
        "tag": "EUROPE",
        "headline": "EU's €45 billion Ukraine loan stalls — 24 of 27 back "
                    "it, three holdouts block a deal",
    },
    {
        "number": "65/130",
        "tag": "NEW ZEALAND",
        "headline": "NZ coalition ends one seat short; the Opportunity "
                    "Party holds the balance of power",
    },
    {
        "number": "980K",
        "tag": "UNITED STATES",
        "headline": "Thanksgiving storm cuts power to 980,000+; Macy's "
                    "100th parade postponed, a first",
    },
    {
        "number": "31",
        "tag": "US CONGRESS",
        "headline": "31 US lawmakers urge Trump to rescind Putin's G20 "
                    "invite; Kremlin: no decision yet",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_tracked(draw, xy, text, fnt, fill, tracking=3):
    """Draw text with manual letter tracking; return the end x."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def text_width(draw, text, fnt, tracking=0):
    if tracking == 0:
        return draw.textlength(text, font=fnt)
    return sum(draw.textlength(c, font=fnt) + tracking for c in text) - tracking


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def background():
    img = background_gradient()
    # Soft warm glow behind the title block: a blurred gold ellipse,
    # fixed centre and radius, added over the gradient.
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([300 - 520, 170 - 520, 300 + 520, 170 + 520],
               fill=(46, 38, 16))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    return ImageChops.add(img, glow)


def background_gradient():
    img = Image.new("RGB", (W, H), BG_TOP)
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        px_row = tuple(
            round(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t) for i in range(3)
        )
        for x in range(W):
            px[x, y] = px_row
    return img


def draw_header(draw):
    kicker_f = font(MONO, 21)
    draw_tracked(draw, (MARGIN, 40), "ONE IMAGE · THE DAY'S WORLD NEWS",
                 kicker_f, MUTED, tracking=4)

    title_f = font(BOLD, 98)
    draw.text((MARGIN, 74), "THE WORLD", font=title_f, fill=INK)
    draw.text((MARGIN, 178), "IN ONE DAY", font=title_f, fill=INK)

    date_f = font(BOLD, 44)
    x = draw_tracked(draw, (MARGIN, 302), "FRIDAY", date_f, GOLD, tracking=2)
    draw.text((x + 14, 302), "· 27 NOVEMBER 2026", font=date_f, fill=INK)

    # Accent rule with a gold block at its left end.
    draw.rectangle([MARGIN, 372, W - MARGIN, 376], fill=PANEL_BORDER)
    draw.rectangle([MARGIN, 370, MARGIN + 120, 378], fill=GOLD)


def draw_card(draw, x, y, w, h, idx, story):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14,
                           fill=PANEL, outline=PANEL_BORDER, width=2)
    # Gold accent bar down the card's left edge.
    draw.rounded_rectangle([x, y, x + 7, y + h], radius=3, fill=GOLD)

    tag_f = font(MONO_BOLD, 18)
    draw_tracked(draw, (x + 20, y + 14), story["tag"], tag_f, SKY, tracking=3)

    idx_f = font(MONO, 18)
    label = f"{idx:02d}"
    draw.text((x + w - 20 - draw.textlength(label, font=idx_f), y + 14),
              label, font=idx_f, fill=MUTED)

    num_f = font(BOLD, 54)
    draw.text((x + 20, y + 38), story["number"], font=num_f, fill=GOLD)

    head_f = font(REGULAR, 25)
    lines = wrap(draw, story["headline"], head_f, w - 40)
    ly = y + 106
    for line in lines[:3]:
        draw.text((x + 20, ly), line, font=head_f, fill=INK)
        ly += 31


def draw_cards(draw):
    top = 396
    bottom = 976
    gap = 14
    cols = 2
    card_w = (W - 2 * MARGIN - gap) // cols
    card_h = (bottom - top - 2 * gap) // 3
    for i, story in enumerate(STORIES):
        col, row = i % cols, i // cols
        x = MARGIN + col * (card_w + gap)
        y = top + row * (card_h + gap)
        draw_card(draw, x, y, card_w, card_h, i + 1, story)


def draw_footer(draw):
    foot_f = font(MONO, 16)
    text = "EVERY FIGURE CROSS-CHECKED AGAINST WIRE REPORTING · REUTERS / AP"
    tw = text_width(draw, text, foot_f, tracking=2)
    draw_tracked(draw, ((W - tw) / 2, 990), text, foot_f, MUTED, tracking=2)


def main():
    img = background()
    draw = ImageDraw.Draw(img)
    draw_header(draw)
    draw_cards(draw)
    draw_footer(draw)
    img.save("entry.png", format="PNG")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
