#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news poster (1024x1024 PNG).

A newspaper front page: masthead with the date, one lead story, four
story cards, a fifth full-width story, and an also-today strip. Every
headline and summary comes from real reporting of Friday 27 November
2026 (10things.news daily briefing and wire reports). Only the Python
standard library plus Pillow are used; the output is deterministic.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
GOLD = (232, 181, 77)
RED = (178, 34, 34)
BLUE = (31, 93, 140)
TEAL = (14, 116, 110)
GREEN = (46, 110, 55)
PURPLE = (94, 63, 141)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
RULE = (200, 192, 172)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_tag(draw, x, y, label, color):
    """A small coloured pill with white bold text; returns its width."""
    fnt = SANS_B(16)
    w = int(draw.textlength(label, font=fnt)) + 22
    h = 28
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=color)
    draw.text((x + 11, y + 5), label, font=fnt, fill=(255, 255, 255))
    return w


def draw_story(draw, x, y, w, tag, color, headline, summary, head_size=27, sum_size=19):
    """A story card: tag pill, bold headline, plain summary. Returns bottom y."""
    draw_tag(draw, x, y, tag, color)
    y += 40
    fnt_h = SANS_B(head_size)
    for line in wrap(draw, headline, fnt_h, w):
        draw.text((x, y), line, font=fnt_h, fill=INK)
        y += head_size + 6
    y += 2
    fnt_s = SANS(sum_size)
    for line in wrap(draw, summary, fnt_s, w):
        draw.text((x, y), line, font=fnt_s, fill=(60, 60, 60))
        y += sum_size + 5
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead ---
    d.rectangle([0, 0, W, 148], fill=NAVY)
    title = "THE WORLD TODAY"
    f_title = SERIF_B(62)
    d.text(((W - d.textlength(title, font=f_title)) / 2, 18), title,
           font=f_title, fill=(255, 255, 255))
    date = "FRIDAY, 27 NOVEMBER 2026"
    f_date = SANS_B(28)
    d.text(((W - d.textlength(date, font=f_date)) / 2, 96), date,
           font=f_date, fill=GOLD)
    d.line([0, 148, W, 148], fill=GOLD, width=4)

    # --- Subhead strip ---
    sub = "ONE DAY IN THE NEWS  •  SIX STORIES FROM AROUND THE WORLD"
    f_sub = SANS_B(19)
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 162), sub,
           font=f_sub, fill=(70, 70, 70))
    d.line([36, 192, W - 36, 192], fill=RULE, width=2)

    # --- Lead story ---
    y = 208
    draw_tag(d, 36, y, "LEAD  •  CONFLICT", RED)
    y += 42
    f_lead = SERIF_B(40)
    for line in wrap(d, "Two Italians killed in Kuwait drone attack", f_lead, W - 72):
        d.text((36, y), line, font=f_lead, fill=INK)
        y += 48
    y += 4
    f_ls = SANS(21)
    lead_sum = ("A drone attack in Kuwait kills two Italian nationals, "
                "in a day of widening conflict across the Middle East.")
    for line in wrap(d, lead_sum, f_ls, W - 72):
        d.text((36, y), line, font=f_ls, fill=(60, 60, 60))
        y += 27
    d.line([36, y + 8, W - 36, y + 8], fill=RULE, width=2)

    # --- Four story cards, two columns ---
    col_w = 464
    xs = [36, 524]
    rows = [
        (0, 388, "DIPLOMACY", BLUE,
         "Trump urges Putin to end aggression in Europe",
         "The US president presses Moscow to halt its campaign across Europe."),
        (1, 388, "CONFLICT", RED,
         "North Korea suspends military aid to Russia",
         "Pyongyang is reported to have halted defence supplies to Moscow."),
        (0, 578, "TRADE", TEAL,
         "US trading partners reject new tariff justification",
         "Allies push back on Washington's latest case for higher tariffs."),
        (1, 578, "AFRICA", GREEN,
         "Congo Ebola cases pass 12,000",
         "Fighting disrupts aid as the outbreak spreads in eastern Congo."),
    ]
    for col, cy, tag, color, head, summ in rows:
        x = xs[col]
        d.rounded_rectangle([x - 8, cy - 8, x + col_w + 8, cy + 168],
                            radius=10, fill=CARD, outline=RULE, width=1)
        draw_story(d, x, cy, col_w, tag, color, head, summ)

    # --- Fifth story, full width ---
    y = 772
    d.line([36, y, W - 36, y], fill=RULE, width=2)
    y += 14
    draw_tag(d, 36, y, "EUROPE", PURPLE)
    y += 40
    f_h = SANS_B(27)
    head = "De Cos chosen as next ECB president"
    d.text((36, y), head, font=f_h, fill=INK)
    y += 36
    f_s = SANS(19)
    summ = ("European leaders pick the former Bank of Spain governor "
            "to lead the central bank.")
    for line in wrap(d, summ, f_s, W - 72):
        d.text((36, y), line, font=f_s, fill=(60, 60, 60))
        y += 25

    # --- Also today strip ---
    y = 884
    d.rectangle([0, y, W, y + 84], fill=(235, 229, 214))
    f_a = SANS_B(18)
    d.text((36, y + 12), "ALSO TODAY", font=f_a, fill=NAVY)
    f_b = SANS(18)
    also = ("UK net migration falls to 77,000, lowest in three decades  •  "
            "Thanksgiving blizzard disrupts travel on the US East Coast  •  "
            "Bangkok oil depot blast injures at least nine")
    yy = y + 38
    for line in wrap(d, also, f_b, W - 72):
        d.text((36, yy), line, font=f_b, fill=(50, 50, 50))
        yy += 23

    # --- Footer ---
    f_f = SANS(15)
    foot = "Sources: 10things.news daily briefing and wire reports, 27 November 2026"
    d.text((36, 984), foot, font=f_f, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
