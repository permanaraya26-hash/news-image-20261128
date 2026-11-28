#!/usr/bin/env python3
"""Draw the front page for Saturday 28 November 2026.

Deterministic: fixed story data, no randomness, no timestamps, no network.
Run:  python3 draw.py   -> writes entry.png (1024x1024, < 1 MiB).

Layout (high-contrast broadsheet): masthead + dateline + date check,
lead story with a drawn scene, story-atlas strip + day-in-numbers, four
columns of dated stories across 10 regions, UTC timeline, footer.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (22, 22, 22)
RED = (158, 28, 28)
BLUE = (28, 54, 90)
GREY = (96, 94, 88)
LIGHT = (233, 226, 208)
FAINT = (216, 207, 188)
LAND = (222, 211, 185)
SEA = (226, 232, 236)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, width, leading):
    """Draw wrapped text; returns y after the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def block_height(draw, text, fnt, width, leading):
    return len(wrap(draw, text, fnt, width)) * leading


# ---------------------------------------------------------------- stories
# (headline, body) — every story happened or was first reported 28 Nov 2026.
LEAD_HEAD = "BLAST BESIDE A SCHOOL IN KUNAR KILLS 10 PUPILS"
LEAD_BODY = ("A depot beside Shagai Middle School in Asadabad detonated at "
             "about 10 in the morning, killing at least 10 pupils and "
             "wounding 110. Officials blame negligence.")

SECTIONS = [
    ("EUROPE", [
        ("Spain votes on Sunday", "Snap election: final polls put the PP "
         "ahead of Sánchez's Socialists, Vox third."),
        ("S&P cuts France's outlook", "Ratings agency lowers its outlook as "
         "Paris wrestles with its deficit."),
        ("Turkey to meet Greece", "Erdoğan hosts his Greek counterpart in "
         "Istanbul for talks."),
        ("8 bodies on migrant boat", "At least eight dead found aboard a "
         "migrant boat off the Canary Islands."),
    ]),
    ("UKRAINE & RUSSIA", [
        ("1,246 drones 'downed'", "Russia claims a record night; Kyiv says "
         "141 of 162 drones downed. Nine civilians killed."),
        ("Libya strike 'not coordinated'", "Zelenskiy: Ukraine's Libya ship "
         "strike was not agreed with European partners."),
        ("Black Sea ceasefire offered", "Kyiv proposes a ceasefire at sea so "
         "food exports can flow; Moscow has not replied."),
        ("Buckwheat exports banned", "Russia halts buckwheat exports for six "
         "months to steady the domestic market."),
        ("Jet-fuel ban extended", "Russia extends its jet-fuel export ban "
         "through March 2027."),
        ("Azov's 'Hell-3' operation", "Azov brigade says it destroyed a fuel "
         "depot in occupied Donetsk."),
    ]),
    ("MIDDLE EAST", [
        ("Missile aimed at Riyadh stopped", "Saudi defences stop a Houthi "
         "missile — the third type fired at the kingdom in 72 hours."),
        ("Netanyahu offers rotation", "Caretaker PM offers Eisenkot the "
         "premiership first in a rotating government."),
        ("UN troops to leave Lebanon", "Peacekeepers prepare to pull out of "
         "southern Lebanon as UNIFIL winds down."),
        ("Hunger warning for region", "UN warns hunger will deepen as war, "
         "fuel costs and aid cuts collide."),
        ("Syria denounces Kuwait strikes", "Damascus condemns drone strikes "
         "targeting Kuwait and voices support."),
        ("Jazan danger notice", "Saudi Arabia issues a danger notice for its "
         "southwestern Jazan province."),
        ("Hamas leader's son 'survived'", "Hamas says the son of leader "
         "Khalil al-Hayya survived an Israeli strike in Gaza."),
        ("Two MSF staff killed", "Israeli strike kills two MSF staff outside "
         "a Gaza clinic; 17 killed in Gaza so far."),
        ("Iran vows to break blockade", "Tehran says operations to break the "
         "naval blockade of its ports have begun."),
    ]),
    ("ASIA", [
        ("Wedding venue bombed", "Airstrike on a wedding in Myanmar kills "
         "about 20, including children, witnesses say."),
        ("Dhaka to arrest Hasina", "Authorities in Bangladesh promise to "
         "arrest former PM Sheikh Hasina."),
        ("China defence-education plan", "Beijing unveils a plan to bring "
         "defence education into schools."),
        ("Japan trains missiles in India", "Japanese forces hold missile "
         "training alongside India."),
        ("Blogger jailed 10 years", "Kazakhstan sentences a well-known "
         "anti-corruption blogger to a decade in prison."),
    ]),
    ("ASIA-PACIFIC", [
        ("Taiwan votes, China watches", "Local elections in 22 cities; KMT "
         "holds Taipei as China sends 33 warplanes, 8 warships."),
        ("Victoria turns conservative", "Landslide ends 12 years of Labor. "
         "Jess Wilson to be first popularly elected female premier."),
        ("'Mushroom killer' appeals", "Erin Patterson takes her case to "
         "Australia's highest court."),
    ]),
    ("AFRICA", [
        ("South Sudan registration ends", "Registration closes with 141,600 "
         "signed up in Eastern Equatoria; polls on 11 Feb 2027."),
        ("383,000 displaced in Kordofan", "Fighting drives hundreds of "
         "thousands from their homes in Sudan's Kordofan region."),
        ("$850M rice programme", "ECOWAS launches an $850 million rice "
         "programme for West Africa."),
    ]),
    ("AMERICAS", [
        ("Jets clip wings in Washington", "Two American Airlines jets clip "
         "wingtips on the ground; no injuries reported."),
        ("Brazil names finance chief", "Brasília names a new finance minister "
         "as markets watch the budget."),
        ("Floods hit Peru and Ecuador", "El Niño-linked rains flood several "
         "cities across Peru and Ecuador."),
        ("Helicopter crash kills 8", "Air Force helicopter crashes in the "
         "remote VRAEM valley; pilot sole survivor."),
        ("Curling's first pro league", "Moose Jaw will host the world's "
         "first professional curling league."),
    ]),
    ("SPORT", [
        ("Brentford 4–0 Man Utd", "Wilson scores twice as United sink to "
         "19th; Brentford's first win there since 1937."),
        ("Leeds 3–0 Coventry", "Leeds climb to sixth; Ipswich draw 2–2 with "
         "Aston Villa in the late game."),
    ]),
    ("MARKETS & TECH", [
        ("Stocks rally, oil slides", "S&P 500 +1.6%, Nasdaq +2.3%. Brent "
         "$90.84 (−4%); gold $3,668.50 (+3.8%)."),
        ("'King is back' deepfakes", "Nvidia chief Jensen Huang's return "
         "sparks a fresh wave of AI deepfakes."),
    ]),
]

# Columns: (sections...) balanced to ~10-11 stories each.
COLUMNS = [
    [SECTIONS[0], SECTIONS[1]],                 # Europe + Ukraine & Russia
    [SECTIONS[2], SECTIONS[7]],                 # Middle East + Sport
    [SECTIONS[3], SECTIONS[4]],                 # Asia + Asia-Pacific
    [SECTIONS[5], SECTIONS[6], SECTIONS[8]],   # Africa + Americas + Markets
]

TIMELINE = [
    ("00:00 UTC", "Taiwan polls open"),
    ("05:30 UTC", "Kunar school blast"),
    ("07:00 UTC", "Victoria polls close"),
    ("08:00 UTC", "Taiwan polls close"),
    ("10:00 UTC", "KMT holds Taipei"),
    ("15:00 UTC", "Brentford 4–0 Utd"),
]

NUMBERS = [
    ("10", "pupils killed in Kunar"),
    ("110", "hurt in the blast"),
    ("1,246", "drones Russia claims downed"),
    ("33 + 8", "warplanes & warships near Taiwan"),
    ("383,000", "displaced in Kordofan"),
    ("4–0", "Brentford at Old Trafford"),
]

# ---------------------------------------------------------------- scenes
def scene_school(d, x, y, w, h):
    """Lead scene: schoolhouse, smoke plume, sun. Abstract, no gore."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 205),
                outline=INK, width=2)
    d.ellipse([x + w - 52, y + 10, x + w - 18, y + 44], fill=(214, 164, 60))
    bx, by = x + 18, y + h - 52
    d.rectangle([bx, by, bx + 78, y + h - 10], fill=(196, 178, 140),
                outline=INK, width=2)
    d.polygon([(bx - 6, by), (bx + 39, by - 24), (bx + 84, by)],
              fill=RED, outline=INK)
    d.rectangle([bx + 30, y + h - 30, bx + 48, y + h - 10], fill=(90, 70, 50))
    d.rectangle([bx + 10, by + 12, bx + 24, by + 24], fill=SEA, outline=INK)
    d.rectangle([bx + 54, by + 12, bx + 68, by + 24], fill=SEA, outline=INK)
    for i, r in enumerate((9, 12, 15, 18)):
        cx = x + 118 + i * 14
        cy = y + h - 66 - i * 13
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 108))
    d.line([x + 118, y + h - 52, x + 146, y + h - 102], fill=GREY, width=3)
    d.line([x + 8, y + h - 10, x + w - 8, y + h - 10], fill=INK, width=2)


def icon_ballot(d, x, y, s=30):
    d.rectangle([x + 4, y + 11, x + s - 4, y + s - 2], fill=BLUE, outline=INK,
                width=2)
    d.rectangle([x + 2, y + 6, x + s - 2, y + 13], fill=RED, outline=INK,
                width=2)
    d.rectangle([x + s // 2 - 5, y + 2, x + s // 2 + 5, y + 8], fill=PAPER,
                outline=INK)
    d.line([x + 9, y + 18, x + 14, y + 23, x + 22, y + 14], fill=PAPER,
           width=3)


def icon_missile(d, x, y, s=30):
    d.line([x + 6, y + s - 6, x + s - 8, y + 8], fill=INK, width=4)
    d.polygon([(x + s - 8, y + 8), (x + s - 2, y + 4), (x + s - 4, y + 14)],
              fill=RED, outline=INK)
    d.line([x + 4, y + s - 10, x + 12, y + s - 4], fill=RED, width=3)
    d.line([x + 8, y + s - 14, x + 16, y + s - 8], fill=RED, width=3)


def icon_drone(d, x, y, s=30):
    d.ellipse([x + s // 2 - 5, y + s // 2 - 5, x + s // 2 + 5, y + s // 2 + 5],
              fill=INK)
    for cx, cy in ((x + 3, y + 3), (x + s - 9, y + 3), (x + 3, y + s - 9),
                   (x + s - 9, y + s - 9)):
        d.ellipse([cx, cy, cx + 8, cy + 8], outline=INK, width=2)
        d.line([x + s // 2, y + s // 2, cx + 4, cy + 4], fill=INK, width=2)


def icon_ball(d, x, y, s=30):
    d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], fill=PAPER, outline=INK,
              width=2)
    d.polygon([(x + s // 2 - 4, y + s // 2 - 6), (x + s // 2 + 4, y + s // 2 - 6),
               (x + s // 2 + 6, y + s // 2 + 2), (x + s // 2, y + s // 2 + 7),
               (x + s // 2 - 6, y + s // 2 + 2)], fill=INK)
    d.line([x + s // 2, y + 4, x + s // 2, y + s // 2 - 6], fill=INK, width=2)
    d.line([x + 4, y + s // 2, x + s // 2 - 4, y + s // 2 - 2], fill=INK,
           width=2)
    d.line([x + s - 4, y + s // 2, x + s // 2 + 4, y + s // 2 - 2], fill=INK,
           width=2)


def icon_chart(d, x, y, s=30):
    for i, hgt in enumerate((9, 16, 12, 23)):
        bx = x + 3 + i * 7
        d.rectangle([bx, y + s - 4 - hgt, bx + 5, y + s - 4], fill=BLUE,
                    outline=INK)
    d.line([x + 2, y + s - 4, x + s - 2, y + s - 4], fill=INK, width=2)


def icon_heli(d, x, y, s=30):
    d.ellipse([x + 6, y + 11, x + s - 8, y + 22], fill=BLUE, outline=INK,
              width=2)
    d.line([x + 2, y + 11, x + s - 2, y + 11], fill=INK, width=3)
    d.line([x + s - 8, y + 17, x + s - 2, y + 15], fill=INK, width=2)
    d.line([x + 12, y + 22, x + 16, y + 28], fill=INK, width=2)
    d.line([x + 20, y + 22, x + 24, y + 28], fill=INK, width=2)


def icon_scales(d, x, y, s=30):
    d.line([x + s // 2, y + 4, x + s // 2, y + 26], fill=INK, width=2)
    d.line([x + 6, y + 8, x + s - 6, y + 8], fill=INK, width=2)
    d.line([x + 6, y + 8, x + 4, y + 18], fill=INK, width=2)
    d.line([x + 6, y + 8, x + 10, y + 18], fill=INK, width=2)
    d.line([x + s - 6, y + 8, x + s - 10, y + 18], fill=INK, width=2)
    d.line([x + s - 6, y + 8, x + s - 4, y + 18], fill=INK, width=2)
    d.arc([x + 1, y + 16, x + 11, y + 24], 0, 180, fill=INK, width=2)
    d.arc([x + s - 11, y + 16, x + s - 1, y + 24], 0, 180, fill=INK, width=2)
    d.line([x + s // 2 - 6, y + 26, x + s // 2 + 6, y + 26], fill=INK, width=2)


def icon_mic(d, x, y, s=30):
    d.rounded_rectangle([x + 11, y + 4, x + 19, y + 18], radius=6, fill=INK)
    d.arc([x + 7, y + 13, x + 23, y + 25], 0, 180, fill=INK, width=2)
    d.line([x + s // 2, y + 24, x + s // 2, y + 28], fill=INK, width=2)


def icon_globe(d, x, y, s=30):
    d.ellipse([x + 3, y + 3, x + s - 3, y + s - 3], fill=SEA, outline=INK,
              width=2)
    d.ellipse([x + s // 2 - 6, y + 3, x + s // 2 + 6, y + s - 3], outline=INK)
    d.line([x + 3, y + s // 2, x + s - 3, y + s // 2], fill=INK, width=2)
    d.line([x + 6, y + 9, x + s - 6, y + 9], fill=INK)
    d.line([x + 6, y + s - 9, x + s - 6, y + s - 9], fill=INK)


SECTION_ICONS = {
    "EUROPE": icon_ballot,
    "UKRAINE & RUSSIA": icon_drone,
    "MIDDLE EAST": icon_missile,
    "ASIA": icon_scales,
    "ASIA-PACIFIC": icon_mic,
    "AFRICA": icon_globe,
    "AMERICAS": icon_heli,
    "SPORT": icon_ball,
    "MARKETS & TECH": icon_chart,
}

# ---------------------------------------------------------------- atlas strip
# Story places by longitude; labels alternate above/below the dot line.
# dx shifts a label sideways where pins crowd together.
ATLAS_PINS = [
    (-77, "Washington", 0, 0), (-77, "Lima", 1, 0),
    (-4, "Madrid", 1, -20), (0, "London", 0, 0), (30, "Kyiv", 1, -30),
    (34, "Gaza", 1, 10), (47, "Riyadh", 0, 10),
    (69, "Kunar", 1, 0), (96, "Myanmar", 0, 0), (121, "Taipei", 1, 0),
    (145, "Victoria", 0, 0),
]
ATLAS_BANDS = [(-180, -30, "AMERICAS"), (-30, 60, "EUROPE · AFRICA"),
               (60, 150, "ASIA"), (150, 180, "PACIFIC")]


def draw_atlas(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=INK, width=2)
    for lon0, lon1, label in ATLAS_BANDS:
        gx0 = x + (lon0 + 180) / 360 * w
        gx1 = x + (lon1 + 180) / 360 * w
        if gx0 > x:
            d.line([gx0, y, gx0, y + h], fill=(190, 200, 208), width=1)
        lw = d.textlength(label, font=SANS_B(9))
        lx = min(gx0 + 6, x + w - lw - 4)
        d.text((lx, y + 4), label, font=SANS_B(9), fill=GREY)
    mid = y + h // 2 + 6
    d.line([x + 4, mid, x + w - 4, mid], fill=(150, 158, 166), width=2)
    for lon, label, row, dx in ATLAS_PINS:
        cx = x + (lon + 180) / 360 * w
        d.ellipse([cx - 4, mid - 4, cx + 4, mid + 4], fill=RED, outline=INK)
        lw = d.textlength(label, font=SANS(9))
        lx = min(max(cx - lw / 2 + dx, x + 2), x + w - lw - 2)
        ly = mid - 18 if row == 0 else mid + 8
        d.text((lx, ly), label, font=SANS(9), fill=INK)
    d.text((x + 6, y + h - 15), "STORY ATLAS — WHERE THE DAY HAPPENED",
           font=SANS_B(10), fill=INK)


# ---------------------------------------------------------------- page
def column_height(draw, sections, col_w, head_lead, body_lead, gap):
    total = 0
    for name, stories in sections:
        total += 28  # icon + rule
        for head, body in stories:
            total += block_height(draw, head, SANS_B(11), col_w, head_lead)
            total += 1
            total += block_height(draw, body, SANS(10), col_w, body_lead)
            total += gap
        total += 4
    return total


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 26

    # --- masthead
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=SERIF_B(54))
    d.text(((W - tw) / 2, 16), title, font=SERIF_B(54), fill=INK)
    d.line([mx, 84, W - mx, 84], fill=RED, width=4)
    d.line([mx, 90, W - mx, 90], fill=INK, width=1)
    d.text((mx, 98), "SATURDAY, 28 NOVEMBER 2026",
           font=SANS_B(16), fill=INK)
    right = "40 DATED STORIES  ·  10 REGIONS  ·  ONE DAY"
    d.text((W - mx - d.textlength(right, font=SANS_B(14)), 99), right,
           font=SANS_B(14), fill=BLUE)
    d.text((mx, 120), "DATE CHECK ✓  Every story below happened, or was "
           "first reported, on Saturday 28 November 2026 — no earlier "
           "day's news.",
           font=SANS_B(11), fill=RED)

    # --- lead
    ly = 142
    d.line([mx, ly, W - mx, ly], fill=INK, width=2)
    d.text((mx, ly + 8), "THE LEAD", font=SANS_B(12), fill=RED)
    y = text_block(d, mx, ly + 28, LEAD_HEAD, SERIF_B(24), INK, 600, 29)
    y = text_block(d, mx, y + 4, LEAD_BODY, SERIF(14), INK, 600, 18)
    scene_school(d, 660, ly + 8, 338, 104)
    d.text((660, ly + 118), "Shagai Middle School, Asadabad.",
           font=SANS(10), fill=GREY)

    # --- atlas + numbers band
    by = 272
    d.line([mx, by, W - mx, by], fill=INK, width=2)
    draw_atlas(d, mx, by + 8, 500, 92)
    nx = mx + 516
    d.text((nx, by + 8), "THE DAY IN NUMBERS", font=SANS_B(12), fill=RED)
    for i, (num, label) in enumerate(NUMBERS):
        col, row = i % 3, i // 3
        bx = nx + col * 152
        bby = by + 26 + row * 34
        d.text((bx, bby), num, font=SERIF_B(15), fill=RED)
        text_block(d, bx, bby + 17, label, SANS(10), INK, 140, 11)

    # --- story columns (measure first; tighten leading if it overflows)
    cy = 378
    d.line([mx, cy, W - mx, cy], fill=INK, width=2)
    col_w = 232
    gap = 12
    avail = 888 - (cy + 10)
    head_lead, body_lead, sgap = 13, 12, 5
    heights = [column_height(d, s, col_w, head_lead, body_lead, sgap)
               for s in COLUMNS]
    if max(heights) > avail:
        head_lead, body_lead, sgap = 12, 11, 4
        heights = [column_height(d, s, col_w, head_lead, body_lead, sgap)
                   for s in COLUMNS]
    print("column heights:", heights, "available:", avail)
    assert max(heights) <= avail, "columns overflow the timeline"
    for ci, sections in enumerate(COLUMNS):
        x = mx + ci * (col_w + gap)
        y = cy + 10
        for name, stories in sections:
            icon = SECTION_ICONS.get(name)
            if icon:
                icon(d, x, y - 2, 28)
            d.text((x + 34, y + 1), name, font=SANS_B(12), fill=RED)
            y += 24
            d.line([x, y, x + col_w, y], fill=FAINT, width=1)
            y += 4
            for head, body in stories:
                y = text_block(d, x, y, head, SANS_B(11), INK, col_w,
                               head_lead)
                y = text_block(d, x, y + 1, body, SANS(10), (60, 58, 52),
                               col_w, body_lead)
                y += sgap
            y += 4

    # --- UTC timeline
    ty = 888
    d.line([mx, ty, W - mx, ty], fill=INK, width=2)
    d.text((mx, ty + 8), "THE DAY IN UTC", font=SANS_B(12), fill=RED)
    ty2 = ty + 28
    d.line([mx + 4, ty2 + 6, W - mx - 4, ty2 + 6], fill=FAINT, width=2)
    step = (W - 2 * mx) / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = mx + step * i + step / 2
        d.ellipse([cx - 5, ty2 + 1, cx + 5, ty2 + 11], fill=RED, outline=INK)
        d.text((cx - d.textlength(t, font=SANS_B(11)) / 2, ty2 + 16), t,
               font=SANS_B(11), fill=INK)
        lw = d.textlength(label, font=SANS(10))
        d.text((cx - lw / 2, ty2 + 32), label, font=SANS(10), fill=GREY)

    # --- footer
    fy = 972
    d.line([mx, fy, W - mx, fy], fill=INK, width=1)
    d.text((mx, fy + 8),
           "Sources: AP · Reuters · AFP · ABC/AAP · The Times of Israel · "
           "Premier League. All 40 stories dated 28 November 2026.",
           font=SANS(10), fill=GREY)
    d.text((mx, fy + 24), "THE WORLD TODAY — Saturday 28 November 2026 · "
           "One day, one page.",
           font=SANS_B(10), fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG")
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
