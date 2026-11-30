#!/usr/bin/env python3
"""Draw 1024x1024 world news image for 29 Nov 2026. Deterministic, no network."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size)

def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), "#0e1a2b")
d = ImageDraw.Draw(img)

# header band
d.rectangle([0, 0, W, 148], fill="#c8102e")
d.text((36, 22), "WORLD NEWS", font=font(64, True), fill="white")
d.text((36, 96), "SUNDAY, 29 NOVEMBER 2026  •  THE DAY IN 6 STORIES", font=font(24, True), fill="#ffd9de")
d.text((W-36, 34), "29 NOV", font=font(44, True), fill="white", anchor="ra")
d.text((W-36, 92), "2026", font=font(24, True), fill="#ffd9de", anchor="ra")
d.rectangle([0, 148, W, 154], fill="#f2b705")

# hero - Spain
d.rounded_rectangle([28, 172, 996, 452], radius=18, fill="#ffffff")
d.rounded_rectangle([28, 172, 996, 214], radius=18, fill="#12294d")
d.rectangle([28, 196, 996, 214], fill="#12294d")
d.text((48, 180), "★  TOP STORY  •  EUROPE  •  SPAIN", font=font(20, True), fill="#f2b705")
# ballot box illustration (simple shapes)
d.rounded_rectangle([700, 240, 950, 420], radius=12, fill="#eef2f7", outline="#c8102e", width=4)
d.rectangle([740, 300, 910, 420], fill="#c8102e")
d.rectangle([770, 262, 880, 302], fill="white", outline="#12294d", width=3)
d.text((825, 268), "✓", font=font(28, True), fill="#12294d", anchor="mm")
d.text((825, 350), "186 / 350", font=font(28, True), fill="white", anchor="mm")
d.text((825, 392), "SEATS", font=font(18, True), fill="white", anchor="mm")
d.text((48, 232), "SPAIN TURNS RIGHT", font=font(44, True), fill="#0e1a2b")
for i, line in enumerate(wrap(d, "Right-wing bloc wins a majority as PM Sanchez concedes defeat after the general election.", font(22), 620)):
    d.text((48, 292 + i*30), line, font=font(22), fill="#333333")
d.text((48, 392), "People's Party + Vox take 186 seats.", font=font(20, True), fill="#c8102e")

# 5 small cards, 2 cols x 3 rows (last row 1 card + footer note? use 2 cols, 3 rows = 6 slots, 5 stories + 1 facts box)
stories = [
    ("UKRAINE", "#0b6e4f", "CEASEFIRE OFFER ON THE FRONT LINE",
     "Zelenskyy offers a front-line ceasefire ahead of US-mediated talks in Abu Dhabi. Drone attacks kill 6, wound 20+."),
    ("STRAIT OF HORMUZ", "#8a5a00", "TWO MORE TANKERS HIT",
     "Iran's Revolutionary Guard says two oil tankers hit mines and burned in the Strait of Hormuz."),
    ("MYANMAR", "#5b2a86", "AIRSTRIKES KILL DOZENS",
     "Military airstrikes hit a wedding venue and a school in Rakhine and Kayah. Dozens of civilians killed."),
    ("PERU & ECUADOR", "#0b5fa5", "EL NINO FLOODS KILL 34",
     "Catastrophic floods swamp Peru and Ecuador. At least 34 dead in Ecuador; 47,000 people affected."),
    ("TAIWAN", "#a31621", "RULING PARTY WINS 10 OF 22",
     "Taiwan's DPP wins 10 of 22 mayoral and county races in local elections on Saturday."),
]
# grid: x 28 / 524, y 468, 636, 804 ; w 472, h 152
positions = [(28, 468), (524, 468), (28, 636), (524, 636), (28, 804)]
for (x, y), (tag, col, head, body) in zip(positions, stories):
    d.rounded_rectangle([x, y, x+472, y+152], radius=14, fill="white")
    d.rounded_rectangle([x, y, x+472, y+38], radius=14, fill=col)
    d.rectangle([x, y+22, x+472, y+38], fill=col)
    d.text((x+16, y+9), tag, font=font(16, True), fill="white")
    lines = wrap(d, head, font(20, bold=True), 440)
    for i, line in enumerate(lines[:2]):
        d.text((x+16, y+48 + i*26), line, font=font(20, bold=True), fill="#0e1a2b")
    blines = wrap(d, body, font(16), 440)
    for i, line in enumerate(blines[:3]):
        d.text((x+16, y+82 + i*19), line, font=font(16), fill="#444444")

# facts box in last slot
x, y = 524, 804
d.rounded_rectangle([x, y, x+472, y+152], radius=14, fill="#12294d")
d.text((x+16, y+12), "ALSO ON 29 NOVEMBER", font=font(16, True), fill="#f2b705")
d.text((x+16, y+42), "•  M5.0 quake off Los Angeles", font=font(17), fill="white")
d.text((x+16, y+68), "•  Black Friday online sales: $13.1bn", font=font(17), fill="white")
d.text((x+16, y+94), "•  Pakistan to send troops to Saudi Arabia", font=font(17), fill="white")
d.text((x+16, y+120), "•  Tesla / SpaceX $3.5tn merger talk", font=font(17), fill="white")

# footer
d.text((36, 978), "Sources: BBC News  •  The New York Times  •  Reuters  •  Associated Press  •  29 November 2026", font=font(15), fill="#9fb0c3")
img.save(OUT, "PNG", optimize=True)
print(f"saved {OUT} {img.size} {os.path.getsize(OUT)} bytes")
