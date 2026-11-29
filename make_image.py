#!/usr/bin/env python3
"""Draw the news-image-20261128 poster (1024x1024 PNG) with Pillow.

Build-time script only: run it once locally to produce entry.png, which
is committed to the repo. The graded entry point (main.py) only copies
the committed entry.png, so the sandbox run needs no Pillow.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# Palette: newspaper front page — ink navy, paper white, red accent.
NAVY = (13, 30, 58)
NAVY2 = (24, 48, 86)
RED = (178, 34, 34)
AMBER = (214, 138, 20)
PAPER = (250, 247, 240)
INK = (18, 18, 18)
GREY = (90, 90, 90)
LINE = (200, 196, 188)
TEAL = (14, 110, 110)
GREEN = (32, 110, 52)
PURPLE = (96, 58, 140)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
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


def draw_wrapped(draw, text, fnt, x, y, width, fill, spacing=4):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def chip(draw, x, y, label, color):
    """Small coloured tag; returns width used."""
    fnt = font(SANS_B, 20)
    w = int(draw.textlength(label, font=fnt)) + 22
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=6, fill=color)
    draw.text((x + 11, y + 4), label, font=fnt, fill=(255, 255, 255))
    return w


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=RED)
    d.text((36, 22), "THE WORLD IN ONE PAGE",
           font=font(SANS_B, 26), fill=(255, 255, 255))
    d.text((36, 58), "SATURDAY  28  NOVEMBER  2026",
           font=font(SERIF_B, 44), fill=(255, 255, 255))
    d.text((36, 116), "Six stories that defined the day  •  Every story verified from 28 Nov reporting",
           font=font(SANS, 21), fill=(190, 200, 220))

    # ---- Lead story: Taiwan ---------------------------------------------
    # Left: headline + standfirst. Right: drawn ballot-box / jet panel.
    d.rectangle([36, 178, 988, 470], outline=NAVY, width=3)
    d.rectangle([36, 178, 988, 214], fill=RED)
    d.text((52, 184), "LEAD STORY  —  ASIA", font=font(SANS_B, 22),
           fill=(255, 255, 255))
    y = 232
    y = draw_wrapped(d, "TAIWAN VOTES AS", font(SERIF_B, 46), 52, y, 580, NAVY, 2)
    y = draw_wrapped(d, "CHINA SENDS", font(SERIF_B, 46), 52, y, 580, NAVY, 2)
    y = draw_wrapped(d, "WARPLANES", font(SERIF_B, 46), 52, y, 580, RED, 2)
    y += 6
    y = draw_wrapped(
        d,
        "Voters choose mayors in all 22 cities and counties, and vote on "
        "restarting nuclear power, as Beijing sends 33 warplanes and "
        "8 warships around the island.",
        font(SANS, 21), 52, y, 580, INK, 4)

    # Right-hand art panel: ballot box + jets over a stylised island.
    px0, py0, px1, py1 = 648, 232, 968, 452
    d.rectangle([px0, py0, px1, py1], fill=NAVY2)
    # stylised island, right side, kept clear of the ballot box and caption
    d.polygon([(px0 + 225, py1 - 34), (px0 + 205, py0 + 130),
               (px0 + 225, py0 + 70), (px0 + 260, py0 + 40),
               (px0 + 285, py0 + 90), (px0 + 270, py0 + 140),
               (px0 + 285, py1 - 34)], fill=(58, 120, 90))
    # ballot box, left side
    d.rectangle([px0 + 28, py0 + 120, px0 + 138, py1 - 34], fill=(255, 255, 255))
    d.rectangle([px0 + 20, py0 + 104, px0 + 146, py0 + 122], fill=RED)
    d.rectangle([px0 + 68, py0 + 110, px0 + 92, py0 + 116], fill=NAVY)
    d.text((px0 + 40, py0 + 142), "VOTE", font=font(SANS_B, 28), fill=NAVY)
    # ballot slip going in
    d.polygon([(px0 + 70, py0 + 70), (px0 + 105, py0 + 70), (px0 + 100, py0 + 104),
               (px0 + 75, py0 + 104)], fill=(255, 255, 255))
    d.line([(px0 + 78, py0 + 82), (px0 + 96, py0 + 82)], fill=RED, width=3)
    d.line([(px0 + 78, py0 + 92), (px0 + 90, py0 + 92)], fill=RED, width=3)
    # two jets, top right
    for jx, jy, s in ((px0 + 215, py0 + 18, 1.0), (px0 + 255, py0 + 48, 0.7)):
        d.polygon([(jx, jy), (jx + 52 * s, jy + 9 * s), (jx + 12 * s, jy + 13 * s),
                   (jx + 2 * s, jy + 24 * s), (jx - 7 * s, jy + 9 * s)],
                  fill=(220, 220, 220))
    # solid caption strip at the bottom of the panel
    d.rectangle([px0, py1 - 32, px1, py1], fill=(8, 18, 36))
    d.text((px0 + 12, py1 - 27), "33 warplanes  •  8 warships",
           font=font(SANS_B, 19), fill=(255, 255, 255))

    # ---- Five more stories ----------------------------------------------
    stories = [
        ("AFGHANISTAN", RED,
         "Blast at school in Kunar kills 10, wounds 110",
         "Explosives depot beside a school in Asadabad blows up; officials blame negligence."),
        ("UKRAINE WAR", NAVY2,
         "Record drone night: Russia claims 1,246 shot down",
         "Over 400 were aimed at the capital, Moscow says; Kyiv offers a Black Sea ceasefire."),
        ("KENYA", TEAL,
         "Doomsday cult leader guilty of 123 deaths",
         "Convicted over 123 followers he told to fast to death in the Shakahola forest."),
        ("AUSTRALIA", GREEN,
         "Victoria swings: 12 years of Labor end",
         "Conservatives win a landslide, ousting Labor after more than a decade in power."),
        ("ISRAEL", PURPLE,
         "Netanyahu offers unity — rival to lead first",
         "He would let rival Gadi Eisenkot lead a unity government first, in a bid to hold power."),
    ]
    y = 490
    for tag, color, head, body in stories:
        chip(d, 36, y, tag, color)
        d.text((36, y + 34), head, font=font(SERIF_B, 28), fill=INK)
        body_lines = wrap(d, body, font(SANS, 18), 952)
        by = y + 64
        for line in body_lines[:1]:
            d.text((36, by), line, font=font(SANS, 18), fill=GREY)
        y += 92
        if tag != "ISRAEL":
            d.line([36, y - 2, 988, y - 2], fill=LINE, width=2)

    # ---- Footer ticker ----------------------------------------------------
    d.rectangle([0, 956, W, H], fill=NAVY)
    d.text((36, 964), "ALSO TODAY:",
           font=font(SANS_B, 20), fill=(255, 210, 90))
    d.text((210, 964), "Black Friday online spend hits a record $13.1bn (+11%)",
           font=font(SANS, 18), fill=(220, 228, 240))
    d.text((36, 992), "Peru helicopter crash kills 8  •  Germany passes €556bn budget  •  US disables ship off Iran",
           font=font(SANS, 18), fill=(220, 228, 240))

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
