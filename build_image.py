"""Draw the front page for Friday 4 December 2026.

A plain newspaper front page: masthead, one lead story and five more,
all drawn with Pillow. No network, no external assets, deterministic:
running it twice produces the same PNG bytes.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 243, 234)
INK = (24, 24, 28)
NAVY = (18, 38, 74)
RED = (168, 32, 28)
GOLD = (176, 132, 32)
GREY = (92, 90, 84)
RULE = (180, 174, 160)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width, word by word."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        line = ""
        for word in words:
            trial = f"{line} {word}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_wrapped(draw, text, fnt, x, y, width, fill, spacing=4):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def headline_block(draw, x, y, w, kicker, headline, body, accent,
                   head_size=30, body_size=19, head_lines=None):
    """One story: coloured kicker, headline, body text. Returns bottom y."""
    draw.rectangle([x, y, x + w, y + 5], fill=accent)
    y += 14
    draw.text((x, y), kicker, font=font(SANS_BOLD, 17), fill=accent)
    y += 26
    head_font = font(SERIF_BOLD, head_size)
    lines = wrap(draw, headline, head_font, w)
    if head_lines:
        lines = lines[:head_lines]
    for line in lines:
        draw.text((x, y), line, font=head_font, fill=INK)
        y += head_size + 4
    y += 4
    y = draw_wrapped(draw, body, font(SANS, body_size), x, y, w, (52, 50, 46))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.text((W // 2, 18), "THE WORLD IN ONE DAY",
              font=font(SERIF_BOLD, 54), fill=(245, 240, 226),
              anchor="ma")
    draw.text((W // 2, 84), "FRIDAY 4 DECEMBER 2026",
              font=font(SANS_BOLD, 22), fill=(214, 196, 130), anchor="ma")
    draw.line([28, 132, W - 28, 132], fill=RULE, width=2)

    # --- lead story: Sarov --------------------------------------------
    y = headline_block(
        draw, 28, 148, W - 56,
        kicker="RUSSIA  ·  LEAD STORY",
        headline="Blast at Russia's secret nuclear city kills five",
        body=("An explosion and fire at Russia's main nuclear-weapons research "
              "centre in the closed city of Sarov killed five workers. Officials "
              "blamed a gunpowder charge that detonated by itself in a workshop "
              "making conventional munitions, and said radiation levels stayed normal."),
        accent=RED, head_size=40, body_size=21)
    draw.line([28, y + 12, W - 28, y + 12], fill=RULE, width=2)

    # --- middle row: Kyiv and the Houthi strike -----------------------
    mid_y = y + 26
    col_w = (W - 56 - 24) // 2
    left_bottom = headline_block(
        draw, 28, mid_y, col_w,
        kicker="UKRAINE",
        headline="Kyiv mall hit on third day of strikes",
        body=("A Russian strike hit the roof of the Oasis shopping centre in "
              "Obolon, killing four people; a fifth person died elsewhere in "
              "the capital as attacks ran for a third straight day."),
        accent=NAVY, head_size=27, body_size=18)
    right_bottom = headline_block(
        draw, 28 + col_w + 24, mid_y, col_w,
        kicker="MIDDLE EAST",
        headline="Syrian navy chief killed at Saudi base",
        body=("Syria's navy commander and three officers died at a Saudi naval "
              "base. Damascus and Riyadh called it a training accident; the "
              "Houthis claimed a missile strike. Seven more were hurt."),
        accent=NAVY, head_size=27, body_size=18)
    row_bottom = max(left_bottom, right_bottom)
    draw.line([28, row_bottom + 12, W - 28, row_bottom + 12], fill=RULE, width=2)

    # --- bottom row: three stories ------------------------------------
    bot_y = row_bottom + 26
    third = (W - 56 - 48) // 3
    b1 = headline_block(
        draw, 28, bot_y, third,
        kicker="VENEZUELA",
        headline="González comes home after 27 months in exile",
        body=("Edmundo González flew home to Caracas after 27 months in exile "
              "in Spain, greeted at the airport by María Corina Machado."),
        accent=GOLD, head_size=24, body_size=17)
    b2 = headline_block(
        draw, 28 + third + 24, bot_y, third,
        kicker="DISINFORMATION",
        headline="The call that never happened",
        body=("Russia summoned the British and French envoys over a purported "
              "Macron–Burnham transcript. London and Paris called it a fake."),
        accent=GOLD, head_size=24, body_size=17)
    b3 = headline_block(
        draw, 28 + 2 * (third + 24), bot_y, third,
        kicker="NORWAY",
        headline="Trump cheers Nobel chair's ouster",
        body=("Donald Trump seized on the removal of Nobel Peace Prize chair "
              "Jørgen Watne Frydnes, denied a second term days before the ceremony."),
        accent=GOLD, head_size=24, body_size=17)
    bottom = max(b1, b2, b3)

    # --- footer --------------------------------------------------------
    draw.line([28, H - 44, W - 28, H - 44], fill=RULE, width=2)
    draw.text((W // 2, H - 36),
              "Six stories from Friday 4 December 2026  ·  AP · Reuters · AFP · CNN · BBC · Al Jazeera",
              font=font(SANS, 15), fill=GREY, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
