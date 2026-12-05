#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024 PNG).

Data-driven: every story below is structured data taken from the locked
research file for this bounty. Flat shapes only, warm paper, dark ink,
one red accent for the lead and a small flat accent per card.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
INK = (26, 23, 20)
MUTED = (96, 88, 78)
RULE = (26, 23, 20)
RED = (184, 29, 36)
CREAM = (252, 248, 238)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_XBOLD = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"
SANS_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"

DATE_LINE = "SATURDAY 5 DECEMBER 2026"
SUBTITLE = "T H E   W O R L D   I N   O N E   D A Y"

LEAD = {
    "tag": "AMERICAS · JUSTICE",
    "headline": ["FIRING SQUAD", "AT FORT HOOD"],
    "sub": "First US military execution since 1961 — today, 1pm Texas",
    "detail": "Nidal Hasan killed 13 in 2009 · Supreme Court declined a delay Friday",
    "clock": "1 PM CT",
}

CARDS = [
    {"tag": "ASIA-PACIFIC", "accent": (178, 84, 32), "icon": "mountain",
     "headline": ["PAPUA: 62 DEAD"], "fact": "69 injured; services restored Sat",
     "sub": "Wamena unrest; 11,111 displaced"},
    {"tag": "AMERICAS", "accent": (31, 95, 139), "icon": "plane",
     "headline": ["LEAFLETS OVER", "HAVANA"], "sub": "Cuba scrambles jet over capital"},
    {"tag": "EUROPE · WAR", "accent": (90, 70, 140), "icon": "building",
     "headline": ["KYIV", "EMBASSIES HIT"], "sub": "German mission damaged in Kyiv"},
    {"tag": "CLIMATE", "accent": (196, 116, 18), "icon": "sunwave",
     "headline": ["RECORD EL NINO"], "fact": "Near-100% through March 2027",
     "sub": "Strongest since 1950; Pacific +3.6C"},
    {"tag": "MIDDLE EAST", "accent": (38, 122, 106), "icon": "tent",
     "headline": ["GAZA TENTS", "FLOODED"], "sub": "22,500 tents in winter storm"},
    {"tag": "ASIA · SECURITY", "accent": (150, 44, 66), "icon": "pick",
     "headline": ["HOSTAGES AT", "REKO DIQ"], "sub": "Balochistan: rescue under way"},
]

BRIEFS = [
    ("ASIA", "KIM HOME FROM CHINA — visit ends"),
    ("SPORT", "CHESS: SINDAROV 5.5-3.5 GUKESH"),
    ("SPACE", "SPACEX TODAY — Falcon 9 launch"),
    ("ASIA", "INDIA: 4 CHEETAH CUBS, total 66"),
    ("ASIA", "RBI TO 6.00% — +50bp vs inflation"),
    ("MARKETS", "BITCOIN UNDER $50K — Friday slide"),
    ("M.EAST", "LEBANON: 3 SOLDIERS HURT, grenade"),
    ("AFRICA", "UN $2.8B APPEAL — Horn famine risk"),
    ("AMERICAS", "BOLTON JAILED 6 MONTHS Friday"),
    ("MARKETS", "NASDAQ -2.37% — Nvidia -7.8%"),
]

NUMBERS = [
    ("1961", "first since"),
    ("13", "killed in 2009"),
    ("62", "Papua dead"),
    ("11,111", "displaced"),
    ("22,500", "tents flooded"),
    ("+3.6C", "Pacific anomaly"),
    ("5.5-3.5", "chess score"),
    ("6.00%", "RBI rate"),
]

FOOTER = "World news — Saturday 5 December 2026 · One page, six regions"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, start, max_w, min_size=10):
    size = start
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, min_size)


def star(draw, cx, cy, r, fill):
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def draw_icon(draw, kind, x, y, s, color):
    """Simple one-colour flat icon inside a s x s box at (x, y)."""
    if kind == "mountain":
        draw.polygon([(x, y + s), (x + s * 0.45, y + s * 0.15), (x + s, y + s)], fill=color)
        draw.polygon([(x + s * 0.32, y + s * 0.38), (x + s * 0.45, y + s * 0.15),
                      (x + s * 0.58, y + s * 0.38)], fill=CREAM)
    elif kind == "plane":
        draw.polygon([(x, y + s * 0.55), (x + s * 0.75, y + s * 0.2), (x + s, y + s * 0.3),
                      (x + s * 0.45, y + s * 0.62), (x + s * 0.3, y + s * 0.85),
                      (x + s * 0.18, y + s * 0.62)], fill=color)
        for i in range(3):
            lx = x + s * (0.15 + 0.18 * i)
            draw.rectangle([lx, y + s * 0.78, lx + s * 0.1, y + s * 0.92], fill=color)
    elif kind == "building":
        draw.rectangle([x + s * 0.08, y + s * 0.3, x + s * 0.45, y + s], fill=color)
        draw.rectangle([x + s * 0.52, y + s * 0.12, x + s * 0.9, y + s], fill=color)
        star(draw, x + s * 0.5, y + s * 0.32, s * 0.2, RED)
    elif kind == "sunwave":
        draw.ellipse([x + s * 0.28, y, x + s * 0.72, y + s * 0.44], fill=color)
        for i in range(2):
            wy = y + s * (0.62 + 0.2 * i)
            pts = [(x + s * (0.05 + 0.09 * k), wy + (s * 0.05 if k % 2 else -s * 0.05))
                   for k in range(11)]
            draw.line(pts, fill=color, width=max(3, s // 12))
    elif kind == "tent":
        draw.polygon([(x, y + s * 0.75), (x + s * 0.5, y + s * 0.1), (x + s, y + s * 0.75)],
                     fill=color)
        draw.polygon([(x + s * 0.38, y + s * 0.75), (x + s * 0.5, y + s * 0.42),
                      (x + s * 0.62, y + s * 0.75)], fill=CREAM)
        draw.line([(x, y + s * 0.9), (x + s, y + s * 0.9)], fill=color, width=max(3, s // 12))
    elif kind == "pick":
        draw.polygon([(x, y + s), (x + s * 0.5, y + s * 0.3), (x + s, y + s)], fill=color)
        draw.line([(x + s * 0.5, y + s * 0.62), (x + s * 0.5, y + s * 0.18)],
                  fill=CREAM, width=max(3, s // 10))
        draw.arc([x + s * 0.22, y + s * 0.02, x + s * 0.78, y + s * 0.34], 200, 340,
                 fill=CREAM, width=max(3, s // 10))


def draw_lead_scene(draw, x0, y0, x1, y1):
    """Respectful Texas dawn: flat sky bands, low sun, one post, one empty
    chair, thirteen small stars for the thirteen victims, a 1 PM marker."""
    w, h = x1 - x0, y1 - y0
    horizon = y0 + int(h * 0.68)
    draw.rectangle([x0, y0, x1, y0 + int(h * 0.34)], fill=(58, 52, 66))
    draw.rectangle([x0, y0 + int(h * 0.34), x1, y0 + int(h * 0.52)], fill=(150, 84, 66))
    draw.rectangle([x0, y0 + int(h * 0.52), x1, horizon], fill=(226, 156, 92))
    draw.rectangle([x0, horizon, x1, y1], fill=(43, 36, 30))
    # low sun disc on the horizon
    r = int(h * 0.16)
    cx, cy = x0 + int(w * 0.30), horizon
    draw.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(244, 196, 110))
    # thirteen stars in the dark band
    for i in range(13):
        sx = x0 + int(w * (0.06 + 0.072 * i))
        sy = y0 + int(h * (0.10 + (0.07 if i % 2 else 0.0)))
        star(draw, sx, sy, 7, (244, 232, 200))
    # single post silhouette
    px = x0 + int(w * 0.66)
    draw.rectangle([px, horizon - int(h * 0.34), px + 10, horizon + int(h * 0.10)],
                   fill=(20, 16, 13))
    draw.rectangle([px - 16, horizon - int(h * 0.34), px + 26, horizon - int(h * 0.34) + 8],
                   fill=(20, 16, 13))
    # empty chair silhouette beside the post, back rising into the dawn band
    chx, chy = px + int(w * 0.12), horizon - int(h * 0.17)
    cw, chh = 54, int(h * 0.30)
    draw.rectangle([chx, chy, chx + 11, chy + int(chh * 0.55)], fill=(20, 16, 13))
    draw.rectangle([chx, chy + int(chh * 0.52), chx + cw, chy + int(chh * 0.52) + 10],
                   fill=(20, 16, 13))
    draw.rectangle([chx + 5, chy + int(chh * 0.52), chx + 14, chy + chh], fill=(20, 16, 13))
    draw.rectangle([chx + cw - 9, chy + int(chh * 0.52), chx + cw, chy + chh],
                   fill=(20, 16, 13))
    # clock badge
    badge_w, badge_h = 118, 40
    bx, by = x1 - badge_w - 12, y1 - badge_h - 12
    draw.rounded_rectangle([bx, by, bx + badge_w, by + badge_h], radius=8, fill=RED)
    bf = font(SANS_BLACK, 24)
    tw = draw.textlength(LEAD["clock"], font=bf)
    draw.text((bx + (badge_w - tw) / 2, by + 6), LEAD["clock"], font=bf, fill=CREAM)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28
    inner_w = W - 2 * M

    # --- masthead ---
    y = 18
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 8
    date_font = fit_font(d, DATE_LINE, SERIF_BLACK, 76, inner_w)
    tw = d.textlength(DATE_LINE, font=date_font)
    d.text(((W - tw) / 2, y), DATE_LINE, font=date_font, fill=INK)
    y += date_font.size + 8
    sub_font = font(SANS_BOLD, 21)
    tw = d.textlength(SUBTITLE, font=sub_font)
    d.text(((W - tw) / 2, y), SUBTITLE, font=sub_font, fill=MUTED)
    y += 30
    d.line([(M, y), (W - M, y)], fill=RULE, width=4)
    d.line([(M, y + 7), (W - M, y + 7)], fill=RULE, width=1)
    y += 16

    # --- lead ---
    lead_top = y
    scene_w = 392
    scene_x1 = W - M
    scene_x0 = scene_x1 - scene_w
    text_w = scene_x0 - M - 18
    tag_font = font(SANS_BLACK, 19)
    d.rectangle([M, y, M + 12, y + 19], fill=RED)
    d.text((M + 20, y - 1), LEAD["tag"], font=tag_font, fill=RED)
    y += 28
    for line in LEAD["headline"]:
        hf = fit_font(d, line, SERIF_BLACK, 54, text_w, min_size=40)
        d.text((M, y), line, font=hf, fill=INK)
        y += hf.size + 5
    y += 3
    sub_f = fit_font(d, LEAD["sub"], SANS_BOLD, 21, text_w, min_size=16)
    d.text((M, y), LEAD["sub"], font=sub_f, fill=INK)
    y += sub_f.size + 7
    det_f = fit_font(d, LEAD["detail"], SANS_BOLD, 16, text_w, min_size=13)
    d.text((M, y), LEAD["detail"], font=det_f, fill=MUTED)
    y += det_f.size + 8
    note_f = font(SANS_BOLD, 15)
    d.text((M, y), "13 stars for the 13 killed in 2009.", font=note_f, fill=MUTED)
    scene_h = 218
    draw_lead_scene(d, scene_x0, lead_top, scene_x1, lead_top + scene_h)
    y = lead_top + scene_h + 12
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 8

    # --- section header ---
    sec_f = font(SANS_BLACK, 20)
    d.text((M, y), "AROUND THE WORLD", font=sec_f, fill=INK)
    tw = d.textlength("AROUND THE WORLD", font=sec_f)
    d.line([(M + tw + 14, y + 12), (W - M, y + 12)], fill=MUTED, width=1)
    y += 30

    # --- card grid 3 x 2 ---
    gap = 12
    card_w = (inner_w - 2 * gap) // 3
    card_h = 152
    for idx, card in enumerate(CARDS):
        col, row = idx % 3, idx // 3
        cx = M + col * (card_w + gap)
        cy = y + row * (card_h + gap)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=CREAM, outline=INK, width=2)
        d.rectangle([cx, cy, cx + card_w, cy + 8], fill=card["accent"])
        pad = 12
        tagf = font(SANS_BLACK, 15)
        d.text((cx + pad, cy + 15), card["tag"], font=tagf, fill=card["accent"])
        draw_icon(d, card["icon"], cx + card_w - 42, cy + 11, 30, card["accent"])
        hy = cy + 44
        for line in card["headline"]:
            hf = fit_font(d, line, SANS_XBOLD, 36, card_w - 2 * pad, min_size=30)
            d.text((cx + pad, hy), line, font=hf, fill=INK)
            hy += hf.size + 3
        if card.get("fact"):
            ff = fit_font(d, card["fact"], SANS_BOLD, 19, card_w - 2 * pad, min_size=16)
            d.text((cx + pad, hy + 4), card["fact"], font=ff, fill=card["accent"])
        sf = fit_font(d, card["sub"], SANS_BOLD, 17, card_w - 2 * pad, min_size=16)
        d.text((cx + pad, cy + card_h - 28), card["sub"], font=sf, fill=(74, 66, 56))
    y += 2 * card_h + gap + 12
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 8

    # --- briefs, two columns ---
    d.text((M, y), "IN BRIEF", font=sec_f, fill=INK)
    tw = d.textlength("IN BRIEF", font=sec_f)
    d.line([(M + tw + 14, y + 12), (W - M, y + 12)], fill=MUTED, width=1)
    y += 27
    col_w = (inner_w - 24) // 2
    brief_f = font(SANS_BOLD, 16)
    region_f = font(SANS_BLACK, 13)
    for i, (region, text) in enumerate(BRIEFS):
        col, row = i // 5, i % 5
        bx = M + col * (col_w + 24)
        by = y + row * 22
        d.rectangle([bx, by + 4, bx + 9, by + 13], fill=RED)
        d.text((bx + 15, by + 2), region, font=region_f, fill=MUTED)
        rw = d.textlength(region, font=region_f)
        d.text((bx + 21 + rw, by), text, font=brief_f, fill=INK)
    y += 5 * 22 + 9
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 8

    # --- numbers panel ---
    d.text((M, y), "THE DAY IN NUMBERS", font=sec_f, fill=INK)
    tw = d.textlength("THE DAY IN NUMBERS", font=sec_f)
    d.line([(M + tw + 14, y + 12), (W - M, y + 12)], fill=MUTED, width=1)
    y += 27
    cell_w = inner_w // len(NUMBERS)
    lab_f = font(SANS_BOLD, 12)
    for i, (num, label) in enumerate(NUMBERS):
        cx = M + i * cell_w
        nf = fit_font(d, num, SANS_BLACK, 30, cell_w - 8, min_size=20)
        tw = d.textlength(num, font=nf)
        d.text((cx + (cell_w - tw) / 2, y), num, font=nf, fill=RED if i < 2 else INK)
        tw = d.textlength(label, font=lab_f)
        d.text((cx + (cell_w - tw) / 2, y + 36), label, font=lab_f, fill=MUTED)
        if i:
            d.line([(cx, y + 4), (cx, y + 48)], fill=MUTED, width=1)
    y += 56
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 7

    # --- footer ---
    foot_f = font(SANS_BOLD, 15)
    tw = d.textlength(FOOTER, font=foot_f)
    d.text(((W - tw) / 2, y), FOOTER, font=foot_f, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
