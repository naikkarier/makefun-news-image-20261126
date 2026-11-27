"""Draw the 26 November 2026 world-news front page as a 1024x1024 PNG.

Dense edition: two hero stories plus 27 dated wire items, 29 stories
in all across 7 regions. Everything is drawn with PIL, so the output
is fully deterministic: no clock, no random numbers, no network, and
PIL writes no time chunk, so two runs produce byte-identical files.
The headlines were checked live on 27 Nov 2026 against Reuters,
BBC, CNN, the Wall Street Journal, USA Today and the Associated Press.
"""
import os
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
COLOURS = {
    "paper": (247, 243, 232),
    "ink": (20, 24, 38),
    "navy": (16, 32, 64),
    "red": (178, 34, 34),
    "gold": (201, 162, 39),
    "teal": (14, 110, 110),
    "grey": (90, 92, 102),
    "white": (255, 255, 255),
    "green": (16, 120, 60),
    "brown": (120, 70, 20),
    "pale": (220, 225, 235),
    "amber": (245, 200, 60),
    "wave": (120, 180, 220),
}
FONT_PATH = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"

TINT = {
    "MIDDLE EAST": "red",
    "EUROPE": "ink",
    "ASIA": "teal",
    "AMERICAS": "navy",
    "AFRICA": "brown",
    "MARKETS": "green",
    "SPORT": "red",
}

# (region, headline) for the 27 dated wire items, in reading order.
WIRE = [
    ("MIDDLE EAST", "IRGC claims two tankers hit mines near Khasab"),
    ("MIDDLE EAST", "Israeli strikes in Gaza kill nine, incl. Hamas minister"),
    ("MIDDLE EAST", "Saudi coalition downs two Houthi missiles at Riyadh"),
    ("MIDDLE EAST", "Settlers smash foundations of Palestinian homes"),
    ("MIDDLE EAST", "Hamas official and wife among eight killed in Gaza"),
    ("EUROPE", "Zelenskiy warns Russia planning new mass strike"),
    ("EUROPE", "Russian missiles hit Kyiv mall, seven wounded"),
    ("EUROPE", "Drone attack sets Russian refinery in Krasnodar ablaze"),
    ("EUROPE", "North Korea halts missile shipments to Russia"),
    ("EUROPE", "UK-EU treaty carries 10-year termination clause"),
    ("EUROPE", "UK net migration lowest since 1997 at 77,000"),
    ("ASIA", "Bangkok oil refinery blast injures nine"),
    ("ASIA", "Bogor gold mine flood kills 13, 13 missing"),
    ("ASIA", "Hong Kong marks a year since tower fire killed 168"),
    ("ASIA", "Myanmar defies parts of ICJ genocide ruling"),
    ("ASIA", "Hasina return plan puts Bangladesh on edge"),
    ("AMERICAS", "Thanksgiving storm cuts power to 1m in US"),
    ("AMERICAS", "US proposes tariffs on 14 economies, China at 20%"),
    ("AMERICAS", "Macy's parade postponed by storm, a first"),
    ("AMERICAS", "FedEx plane overshoots Miami runway"),
    ("AMERICAS", "Huntingdon train attacker guilty on 14 counts"),
    ("AFRICA", "Congo Ebola outbreak tops 11,600 cases"),
    ("AFRICA", "Cheap HIV jab reaches Africa"),
    ("AFRICA", "Kenyan man says Met Police ruined his life"),
    ("MARKETS", "Dangote refinery shares to list on 1 Dec"),
    ("MARKETS", "SpaceX plan for a million satellites approved"),
    ("SPORT", "Liverpool win 3-0 at Club Brugge, Isak scores twice"),
]


def font(name, size):
    return ImageFont.truetype(FONT_PATH + name, size)


def wrap(draw, text, face, width):
    """Split text into as few lines as fit inside width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=face) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(draw, x, y, text, face, colour, width, leading=None):
    """Draw wrapped text, returning the y below it and the line count."""
    lines = wrap(draw, text, face, width)
    step = leading if leading is not None else int(face.size * 1.25)
    for line in lines:
        draw.text((x, y), line, font=face, fill=colour)
        y += step
    return y, len(lines)


def rect(draw, box, fill, edge=None, width=0):
    draw.rectangle(box, fill=fill)
    if edge is not None:
        draw.rectangle(box, outline=edge, width=width)


def masthead(draw):
    rect(draw, [0, 0, PAGE, 118], COLOURS["navy"])
    draw.text((32, 18), "THE WORLD TODAY",
              font=font(SERIF_BOLD, 58), fill=COLOURS["white"])
    draw.text((32, 84),
              "THURSDAY 26 NOVEMBER 2026  •  29 DATED STORIES  •  7 REGIONS",
              font=font(SANS_BOLD, 20), fill=COLOURS["gold"])
    rect(draw, [0, 118, PAGE, 124], COLOURS["red"])


def hero_kuwait(draw):
    rect(draw, [24, 142, 660, 440], COLOURS["navy"],
         edge=COLOURS["gold"], width=3)
    draw.text((48, 150), "TWO ITALIANS", font=font(SERIF_BOLD, 46),
              fill=COLOURS["white"])
    draw.text((48, 196), "KILLED IN KUWAIT", font=font(SERIF_BOLD, 46),
              fill=COLOURS["white"])
    end, count = para(
        draw, 48, 250,
        "Iranian drone attack kills two Rheinmetall technicians; "
        "Rome blames Tehran.",
        font(SANS_BOLD, 22), COLOURS["gold"], 590, 28)
    print("kuwait sub lines:", count, "ends y:", end)
    end, count = para(
        draw, 48, end + 4,
        "Iran denies responsibility for the strike, the latest "
        "escalation in the Gulf.",
        font(SANS, 19), COLOURS["pale"], 590, 24)
    print("kuwait body lines:", count, "ends y:", end)
    assert end <= 386, "kuwait body overflows into banner"
    draw.text((48, 392), "TEHRAN DENIES RESPONSIBILITY",
              font=font(SANS_BOLD, 18), fill=COLOURS["amber"])
    for i in range(12):
        left = 48 + i * 50
        draw.arc([left, 424, left + 48, 438], 0, 180,
                 fill=COLOURS["wave"], width=3)


def hero_cairo(draw):
    rect(draw, [684, 142, 1000, 440], COLOURS["white"],
         edge=COLOURS["ink"], width=3)
    rect(draw, [684, 142, 1000, 196], COLOURS["teal"])
    draw.text((706, 152), "CAIRO", font=font(SANS_BOLD, 22),
              fill=COLOURS["white"])
    draw.text((706, 206), "TANKER", font=font(SERIF_BOLD, 46),
              fill=COLOURS["ink"])
    draw.text((706, 252), "FIRE KILLS 31", font=font(SERIF_BOLD, 32),
              fill=COLOURS["red"])
    end, count = para(
        draw, 706, 300,
        "A fuel tanker overturns and explodes on Cairo's Ring Road, "
        "killing 31 and charring 27 vehicles.",
        font(SANS, 19), COLOURS["ink"], 272, 24)
    print("cairo body lines:", count, "ends y:", end)
    assert end <= 402, "cairo body overflows into footer"
    draw.text((706, 412), "Driver arrested",
              font=font(SANS_BOLD, 17), fill=COLOURS["grey"])


def wire_grid(draw):
    """Three columns of nine dated items, each tagged by region."""
    columns = [24, 356, 688]
    width = 312
    slot = 60
    top = 456
    for index, (region, headline) in enumerate(WIRE):
        column = index // 9
        row = index % 9
        x = columns[column]
        y = top + row * slot
        draw.text((x, y), "26 NOV", font=font(SANS_BOLD, 13),
                  fill=COLOURS["red"])
        draw.text((x + 62, y), region, font=font(SANS_BOLD, 13),
                  fill=COLOURS[TINT[region]])
        _, count = para(draw, x, y + 18, headline,
                        font(SANS_BOLD, 16), COLOURS["ink"],
                        width, 20)
        print("wire", index + 1, region, "lines:", count)
        assert count <= 2, "wire headline overflows its slot: " + headline
        assert y + 58 <= top + 9 * slot, "wire item overflows the grid"


def main():
    assert len(WIRE) == 27, "wire must hold 27 items"
    regions = {region for region, _ in WIRE}
    assert len(regions) == 7, "wire must span 7 regions, got %d" % len(regions)
    for region, headline in WIRE:
        assert region in TINT, "wire region has no tint: " + region
        assert 0 < len(headline) <= 60, "wire headline length off: " + headline
    image = Image.new("RGB", (PAGE, PAGE), COLOURS["paper"])
    draw = ImageDraw.Draw(image)
    masthead(draw)
    hero_kuwait(draw)
    hero_cairo(draw)
    wire_grid(draw)
    draw.text((24, 1000),
              "ALL STORIES DATED 26 NOVEMBER 2026  •  SOURCES: REUTERS, "
              "BBC, CNN, WSJ, AP",
              font=font(SANS_BOLD, 13), fill=COLOURS["grey"])
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    image.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
