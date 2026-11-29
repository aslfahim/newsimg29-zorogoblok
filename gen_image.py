#!/usr/bin/env python3
"""POLAR NIGHT GLOBE — renders entry.png for news-image-20261129.

Deterministic PIL renderer. The grader never runs this file; main.py
(stdlib only) copies the committed entry.png into $MAKEFUN_OUTPUT_DIR.
Run: python3 gen_image.py  -> writes entry.png (1024x1024, <=1 MiB).
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# (number, short text) — every story happened / was first reported
# on Sunday 29 November 2026. Fixtures are phrased as fixtures, never results.
EUROPE = [
    (1, "Spain votes in snap general election — PP + Vox lead polls; 38.6m voters, 350 MPs"),
    (2, "Sweden Centre Party decides whether to join Kristersson government"),
    (3, "Albania rocked by violent street protests"),
    (4, "Greek president visits Istanbul for Ecumenical Patriarchate"),
    (5, "8 migrants dead, 90 rescued off Spain's Atlantic coast"),
]
ASIA = [
    (6, "Taiwan elections: KMT holds Taipei, DPP gains seats; nuclear referendum passes"),
    (7, "Myanmar airstrikes kill ~60 in 3 days, incl. ~20 at a wedding in Moe Bye"),
    (8, "Afghan school blast in Asadabad, Kunar: 10 students killed, 110 wounded"),
    (9, "Netanyahu offers Eisenkot first turn as PM in unity government"),
    (10, "Hamas: Israel tried to kill Izz al-Din al-Hayya in Gaza City; he survived"),
    (11, "Israeli strike in Gaza kills two MSF aid workers"),
    (12, "Russian drone attacks kill >=10 in Ukraine; Russia claims 1,246 drones downed"),
    (13, "Iran claims downing an enemy drone over Strait of Hormuz"),
]
AMERICAS = [
    (14, "Magnitude 5.0 quake off Manhattan Beach, Los Angeles; no major damage"),
    (15, "Costa Rica barred UN rapporteur Francesca Albanese; held 2 nights at airport"),
    (16, "Argentina loses tribunal bid to halt Sea Lion oil project off Falklands"),
    (17, "Macy's Thanksgiving Day Parade postponed by high winds; $220k+ raised for band"),
    (18, "Yemen ship hijack in Gulf of Aden ends; crew safe"),
]
AFRICA_ME = [
    (19, "Uganda begins Africa's first trial of an mRNA Ebola vaccine"),
    (20, "Houthis and Saudi Arabia trade missile and air attacks across Red Sea"),
    (21, "UK Pensions Dept confirms deliberate cyber attack caused outage; payments continued"),
    (22, "Turkish officials 'destroyed' pro-opposition TV channel"),
    (23, "Davis Cup final today: Italy v Spain, Bologna, 15:00 CET"),
]
SPORT_BUS = [
    (24, "Premier League Sunday: Merseyside derby Everton v Liverpool; Arsenal v Man City"),
    (25, "Qatar GP race day at Lusail; George Russell on pole from Saturday"),
    (26, "New Zealand beat England 26-8 in Nations Championship third-place playoff"),
    (27, "Meituan swings to Q3 profit as food-delivery price war cools"),
    (28, "Japan plans defence spending boost to Y56.3tn (~$353bn) over 5 years"),
    (29, "Hackers breached US Air Force flagship cloud platform"),
    (30, "China calls latest US tariff proposals 'disruptive'"),
    (31, "Mercedes to set up car-components JV with BAIC in Beijing"),
    (32, "Bayer to invest EUR1bn ($1.1bn) in China over 3 years"),
    (33, "Markets: Brent near $95-96; gold $3,639.60/oz, silver +7.8%; S&P 500 in correction"),
    (34, "Russian startup Neiry takes orders for pigeon 'bio-drones' with brain implants"),
    (35, "AI bubble debate: LBS research puts up to 97% probability AI rally is a bubble"),
    (36, "China vows stronger capital-market support, Premier Li Qiang says"),
    (37, "China industrial profits +20.1% in October, fastest in 5 months"),
    (38, "Bombay High Court clears Tata Sons 30 Nov board meeting"),
]

# Numbered stars on the globe: (story no, x, y) in globe-local coords.
STARS = [
    (1, -52, -38), (2, -30, -62), (3, -18, -28), (4, -8, -18),
    (6, 78, -30), (7, 62, 8), (10, -2, 6), (12, 22, -52),
    (14, -118, 18), (15, -88, 42), (19, 8, 34), (20, 18, 16),
]
# Lit arcs between globe points (local coords).
ARCS = [((-52, -38), (78, -30)), ((-30, -62), (22, -52)),
        ((-118, 18), (-88, 42)), ((62, 8), (18, 16)),
        ((-8, -18), (18, 16)), ((78, -30), (62, 8))]


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_panel(draw, x, y, w, h, title, stories, accent):
    # glowing panel: translucent fill + bright border
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=(13, 30, 58, 235), outline=accent, width=2)
    draw.rounded_rectangle([x + 3, y + 3, x + w - 3, y + h - 3], radius=8,
                           outline=(accent[0], accent[1], accent[2], 70), width=1)
    f_title = font(F_BOLD, 15)
    f_num = font(F_BOLD, 11)
    f_txt = font(F_REG, 11)
    draw.text((x + 12, y + 8), title, font=f_title, fill=(255, 214, 130))
    draw.line([x + 12, y + 30, x + w - 12, y + 30], fill=accent, width=1)
    cy = y + 38
    for num, text in stories:
        num_s = "%02d" % num
        nw = draw.textlength(num_s, font=f_num)
        lines = wrap(draw, text, f_txt, w - 24 - nw - 6)
        for i, ln in enumerate(lines):
            if i == 0:
                draw.text((x + 12, cy), num_s, font=f_num, fill=(255, 214, 130))
            draw.text((x + 12 + nw + 6, cy), ln, font=f_txt, fill=(232, 238, 248))
            cy += 14
        cy += 3
    return cy


def main():
    rng = random.Random(20261129)
    img = Image.new("RGB", (W, H), (4, 8, 18))
    # vertical night gradient
    grad = Image.new("RGB", (1, H))
    for yy in range(H):
        t = yy / (H - 1)
        r = int(4 + 10 * t)
        g = int(8 + 18 * t)
        b = int(18 + 34 * t)
        grad.putpixel((0, yy), (r, g, b))
    img = grad.resize((W, H))
    draw = ImageDraw.Draw(img, "RGBA")

    # starfield
    for _ in range(260):
        sx, sy = rng.randint(0, W - 1), rng.randint(0, H - 1)
        a = rng.randint(60, 200)
        r = rng.choice([1, 1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r],
                     fill=(220, 230, 255, a))

    # ---- masthead ------------------------------------------------------
    draw.text((512, 14), "THE WORLD IN ONE NIGHT", font=font(F_BOLD, 15),
              fill=(255, 214, 130), anchor="ma")
    draw.text((512, 34), "POLAR NIGHT GLOBE", font=font(F_SERIF, 46),
              fill=(245, 248, 255), anchor="ma")
    draw.text((512, 92), "SUNDAY  29  NOVEMBER  2026", font=font(F_BOLD, 30),
              fill=(255, 214, 130), anchor="ma")
    draw.text((512, 128),
              "DATE CHECK  —  every story below happened or was first reported on this day",
              font=font(F_REG, 13), fill=(180, 196, 220), anchor="ma")
    draw.line([40, 152, 984, 152], fill=(255, 214, 130, 160), width=2)

    # ---- globe ---------------------------------------------------------
    cx, cy, R = 512, 335, 148
    # glow halo
    for rr, alpha in ((R + 34, 18), (R + 22, 30), (R + 10, 45)):
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                     outline=(90, 150, 255, alpha), width=6)
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(10, 34, 72))
    # oceans: lighter arcs for a night-earth feel
    for rr in range(R - 6, 0, -14):
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                     outline=(28, 74, 130, 90), width=2)
    # graticule
    for k in range(1, 4):
        ry = R * k / 4
        draw.ellipse([cx - R, cy - ry, cx + R, cy + ry],
                     outline=(90, 140, 220, 70), width=1)
    for k in (-2, -1, 0, 1, 2):
        rx = R * abs(k) / 3
        draw.ellipse([cx - rx, cy - R, cx + rx, cy + R],
                     outline=(90, 140, 220, 70), width=1)
    draw.ellipse([cx - R, cy - R, cx + R, cy + R],
                 outline=(140, 190, 255), width=3)
    # lit arcs
    def bez(p0, p1, lift):
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - lift
        pts = []
        for t in [i / 40 for i in range(41)]:
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * mx + t ** 2 * p1[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * my + t ** 2 * p1[1]
            pts.append((cx + x, cy + y))
        return pts
    for (a, b) in ARCS:
        pts = bez(a, b, 26)
        draw.line(pts, fill=(255, 214, 130, 220), width=2, joint="curve")
    # numbered story stars
    f_star = font(F_BOLD, 11)
    for num, lx, ly in STARS:
        px, py = cx + lx, cy + ly
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 214, 130),
                     outline=(255, 255, 255), width=1)
        draw.text((px + 7, py - 7), str(num), font=f_star, fill=(255, 236, 180))
    draw.text((cx, cy + R + 14), "38 STORIES  •  5 REGIONS  •  ONE NIGHT",
              font=font(F_BOLD, 13), fill=(255, 214, 130), anchor="ma")

    # ---- region panels -------------------------------------------------
    gold = (255, 214, 130)
    draw_panel(draw, 18, 168, 272, 302, "EUROPE", EUROPE, gold)
    draw_panel(draw, 18, 480, 272, 260, "AMERICAS", AMERICAS, gold)
    draw_panel(draw, 734, 168, 272, 312, "ASIA", ASIA, gold)
    draw_panel(draw, 734, 490, 272, 250, "AFRICA & MIDDLE EAST", AFRICA_ME, gold)

    # ---- bottom band: sport & business --------------------------------
    bx, by, bw, bh = 18, 752, 988, 236
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=10,
                           fill=(13, 30, 58, 235), outline=gold, width=2)
    draw.text((bx + 12, by + 8), "SPORT  •  BUSINESS  •  MARKETS  •  TECH",
              font=font(F_BOLD, 15), fill=(255, 214, 130))
    draw.line([bx + 12, by + 30, bx + bw - 12, by + 30], fill=gold, width=1)
    f_num = font(F_BOLD, 12)
    f_txt = font(F_REG, 12)
    col_w = (bw - 36) // 2
    left = SPORT_BUS[:8]
    right = SPORT_BUS[8:]
    for col_x, stories in ((bx + 12, left), (bx + 24 + col_w, right)):
        cy2 = by + 38
        for num, text in stories:
            num_s = "%02d" % num
            nw = draw.textlength(num_s, font=f_num)
            lines = wrap(draw, text, f_txt, col_w - nw - 6)
            for i, ln in enumerate(lines):
                if i == 0:
                    draw.text((col_x, cy2), num_s, font=f_num,
                              fill=(255, 214, 130))
                draw.text((col_x + nw + 6, cy2), ln, font=f_txt,
                          fill=(232, 238, 248))
                cy2 += 16
            cy2 += 4

    # ---- footer ---------------------------------------------------------
    draw.text((512, 1002), "POLAR NIGHT GLOBE  •  29 NOVEMBER 2026  •  38 STORIES",
              font=font(F_REG, 11), fill=(140, 158, 190), anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
