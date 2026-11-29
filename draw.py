"""Render the 28 November 2026 world-news front page to entry.png.

Build-time generator only: the shipped entry program (main.py) copies the
finished PNG byte for byte, so the grader needs no fonts or image library.
Everything here is fixed data and fixed geometry -- no clock, no random
numbers, no network -- so two runs write identical bytes.

Run:  python3 draw.py
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
CARD = (255, 255, 255)
INK = (27, 36, 48)
MUTED = (82, 92, 104)
NAVY = (22, 50, 79)
GOLD = (232, 184, 75)
BORDER = (216, 208, 190)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_one_line(draw, text, path, size, max_w):
    """Shrink the font until the text fits on one line."""
    while size > 18 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return font(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- small pictograms, drawn in a 96x56 box at (x, y) -----------------------

def icon_hormuz(d, x, y):
    d.rectangle([x, y + 12, x + 96, y + 44], fill=(62, 116, 160))
    d.polygon([(x, y), (x + 96, y), (x + 96, y + 14), (x + 26, y + 22), (x, y + 18)], fill=(214, 190, 140))
    d.polygon([(x, y + 56), (x + 96, y + 56), (x + 96, y + 42), (x + 36, y + 36), (x, y + 42)], fill=(214, 190, 140))
    d.polygon([(x + 10, y + 30), (x + 66, y + 30), (x + 58, y + 40), (x + 18, y + 40)], fill=(40, 48, 60))
    d.rectangle([x + 18, y + 20, x + 30, y + 30], fill=(179, 58, 43))
    d.rectangle([x + 32, y + 20, x + 44, y + 30], fill=(232, 184, 75))
    d.rectangle([x + 46, y + 20, x + 58, y + 30], fill=(46, 109, 164))
    d.polygon([(x + 70, y + 28), (x + 94, y + 28), (x + 90, y + 36), (x + 74, y + 36)], fill=(120, 130, 142))


def icon_myanmar(d, x, y):
    for hx in (x + 8, x + 52):
        d.rectangle([hx, y + 28, hx + 32, y + 52], fill=(236, 228, 210), outline=INK, width=2)
        d.polygon([(hx - 3, y + 28), (hx + 16, y + 14), (hx + 35, y + 28)], fill=(140, 84, 52))
    cx, cy = x + 48, y + 12
    for dx, dy in ((0, -9), (7, -6), (9, 0), (7, 6), (0, 9), (-7, 6), (-9, 0), (-7, -6)):
        d.line([cx, cy, cx + dx, cy + dy], fill=(217, 116, 32), width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(217, 116, 32))


def icon_taiwan(d, x, y):
    d.ellipse([x + 14, y + 4, x + 44, y + 52], fill=(62, 124, 58))
    d.rectangle([x + 52, y + 24, x + 90, y + 52], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + 62, y + 10, x + 80, y + 28], fill=(255, 255, 255), outline=INK, width=2)
    d.line([x + 66, y + 38, x + 70, y + 43], fill=(179, 58, 43), width=3)
    d.line([x + 70, y + 43, x + 78, y + 32], fill=(179, 58, 43), width=3)


def icon_floods(d, x, y):
    d.rectangle([x + 30, y + 8, x + 66, y + 34], fill=(236, 228, 210), outline=INK, width=2)
    d.polygon([(x + 26, y + 8), (x + 48, y - 2), (x + 70, y + 8)], fill=(140, 84, 52))
    for i, wy in enumerate((y + 34, y + 43, y + 52)):
        pts = [(x + 4 + j * 8, wy + (3 if (j + i) % 2 else -3)) for j in range(12)]
        d.line(pts, fill=(46, 109, 164), width=3)


def icon_bank(d, x, y):
    d.polygon([(x + 8, y + 16), (x + 48, y + 2), (x + 88, y + 16)], fill=(22, 50, 79))
    d.rectangle([x + 10, y + 18, x + 86, y + 23], fill=(22, 50, 79))
    for cx in (x + 16, x + 34, x + 52, x + 70):
        d.rectangle([cx, y + 25, cx + 8, y + 46], fill=(150, 160, 172))
    d.rectangle([x + 8, y + 48, x + 88, y + 53], fill=(22, 50, 79))


def icon_albania(d, x, y):
    d.arc([x + 2, y - 6, x + 70, y + 40], start=300, end=60, fill=(46, 109, 164), width=4)
    for i, cx in enumerate((x + 18, x + 36, x + 54, x + 72)):
        cy = y + 36 + (4 if i % 2 else 0)
        d.ellipse([cx - 6, cy - 12, cx + 6, cy], fill=(27, 36, 48))
        d.rectangle([cx - 7, cy + 1, cx + 7, cy + 16], fill=(179, 58, 43) if i % 2 else (46, 109, 164))


STORIES = [
    ("STRAIT OF HORMUZ", "HORMUZ CLAIMS CLASH",
     "Iran claimed seized tankers, a carrier hit, a $2.5m toll. "
     "CENTCOM: all false.",
     (179, 58, 43), icon_hormuz),
    ("MYANMAR", "AIR STRIKES KILL 30+",
     "A wedding strike killed 21, including 5 children. "
     "A market strike killed 9.",
     (217, 116, 32), icon_myanmar),
    ("TAIWAN", "DPP 10, KMT 11",
     "Unofficial count: DPP flips Taichung, KMT holds Taipei. "
     "Awaiting confirmation.",
     (62, 124, 58), icon_taiwan),
    ("PERU - ECUADOR", "EL NIÑO FLOODS",
     "Piura: record 143mm in 24 hours, 400 rescued. "
     "Ecuador: 34 dead since August.",
     (46, 109, 164), icon_floods),
    ("UNITED STATES", "BANK SEIZED FRIDAY",
     "United Fidelity ($5.9bn): biggest US failure since 2024. "
     "Branches reopened Saturday.",
     (22, 50, 79), icon_bank),
    ("ALBANIA", "INDEPENDENCE DAY CLASHES",
     "Tirana protesters met water cannon and tear gas. "
     "Health ministry: 35 injured.",
     (122, 62, 120), icon_albania),
]


def panel(d, x, y, w, h, story):
    kicker, headline, body, accent, icon = story
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=2)
    d.rectangle([x, y, x + w, y + 10], fill=accent)
    pad = 18
    inner_w = w - 2 * pad
    d.text((x + pad, y + 22), kicker, font=font(FONT_BOLD, 20), fill=accent)
    icon(d, x + w - pad - 96, y + 18)
    head_font = fit_one_line(d, headline, FONT_BOLD, 37, inner_w)
    d.text((x + pad, y + 84), headline, font=head_font, fill=INK)
    body_font = font(FONT_REG, 26)
    for i, line in enumerate(wrap(d, body, body_font, inner_w)[:4]):
        d.text((x + pad, y + 136 + i * 33), line, font=body_font, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 138], fill=NAVY)
    d.text((36, 18), "WORLD NEWS", font=font(FONT_SERIF, 56), fill=(255, 255, 255))
    d.text((38, 88), "Saturday 28 November 2026", font=font(FONT_BOLD, 34), fill=GOLD)
    tag = "ONE DAY - SIX STORIES"
    tag_font = font(FONT_BOLD, 22)
    tw = d.textlength(tag, font=tag_font)
    d.text((W - 36 - tw, 30), tag, font=tag_font, fill=(255, 255, 255))
    d.rectangle([0, 138, W, 144], fill=(179, 58, 43))

    margin, gap = 32, 14
    col_w = (W - 2 * margin - gap) // 2
    row_h = 268
    for i, story in enumerate(STORIES):
        cx = margin + (i % 2) * (col_w + gap)
        cy = 158 + (i // 2) * (row_h + 12)
        panel(d, cx, cy, col_w, row_h, story)

    foot = "Reports: CENTCOM - Al Jazeera - AP - CNA"
    foot_font = font(FONT_REG, 20)
    fw = d.textlength(foot, font=foot_font)
    d.text(((W - fw) / 2, 990), foot, font=foot_font, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
