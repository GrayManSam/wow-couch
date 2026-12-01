"""Draw the README banner: the three ways to play from the couch, in pixel art, and the wordmark.

Run from the repository root: python3 docs/assets/make_banner.py [OUT.png]
Needs Pillow. Writes docs/assets/banner.png by default.

Left to right: the TV (a little landscape on screen), the couch with a controller floating over
it, a Steam Deck in its dock with the cable running to the TV, and a MacBook streaming from the
cloud. Original art only: no game logos or characters.
"""

import sys

from PIL import Image, ImageDraw

W, H, S = 248, 42, 6
OUT = sys.argv[1] if len(sys.argv) > 1 else "docs/assets/banner.png"
FLOOR = 35


def rgb(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)


BG = rgb("16171A")
CHALK = rgb("F4F1EA")
FLOOR_C = rgb("E2DDD2")
BRASS = rgb("F0A830")
TERRA = rgb("C8643C")
FRAME = rgb("3A3530")
SKY = rgb("4A7FC0")
HILL = rgb("5FA052")
HILL2 = rgb("3F7F3A")
DECK = rgb("2B2D31")
DECK_SCR = rgb("6FA8DC")
DOCK = rgb("4A4D54")
SILVER = rgb("C9CCD1")
PAD = rgb("E8E6E0")
GREEN, RED, BLUE, YELLOW = rgb("5DBB63"), rgb("E0533D"), rgb("4C8BF5"), rgb("F2C230")

px: dict[tuple[int, int], tuple] = {}


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        px[(x, y)] = c


def rect(x, y, w, h, c):
    for i in range(w):
        for j in range(h):
            put(x + i, y + j, c)


def sprite(x, top, rows, pal):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != ".":
                put(x + i, top + j, pal[ch])


def sparkle(x, y, c, r=2):
    for d in range(-r, r + 1):
        put(x + d, y, c)
        put(x, y + d, c)


rect(4, FLOOR, 170, 1, FLOOR_C)

# ---- the TV: frame, a landscape with a sun, stand
TX, TY, TW, TH = 6, 6, 42, 25
rect(TX, TY, TW, TH, FRAME)
rect(TX + 2, TY + 2, TW - 4, TH - 4, SKY)
for i in range(TW - 4):                                  # two rolling hills
    x = TX + 2 + i
    h1 = 7 + round(3 * __import__("math").sin(i / 6.0))
    h2 = 4 + round(2 * __import__("math").sin(i / 4.0 + 2))
    for y in range(TY + TH - 2 - h1, TY + TH - 2):
        put(x, y, HILL)
    for y in range(TY + TH - 2 - h2, TY + TH - 2):
        put(x, y, HILL2)
rect(TX + 29, TY + 5, 4, 4, BRASS)                       # sun
rect(TX + 30, TY + 4, 2, 6, BRASS)
rect(TX + 28, TY + 6, 6, 2, BRASS)
rect(TX + TW // 2 - 2, TY + TH, 4, 2, shade(FRAME, 1.3))  # stand
rect(TX + TW // 2 - 7, TY + TH + 2, 14, 2, shade(FRAME, 1.3))
put(TX + TW - 4, TY + TH - 2, GREEN)                     # power light

# ---- the couch
CX = 56
rect(CX + 4, 21, 38, 7, TERRA)                           # backrest
rect(CX + 4, 21, 38, 1, shade(TERRA, 1.25))
rect(CX + 22, 22, 1, 5, shade(TERRA, 0.75))              # cushion seam
rect(CX + 4, 28, 38, 4, shade(TERRA, 1.12))              # seat
rect(CX + 4, 28, 38, 1, shade(TERRA, 1.3))
rect(CX, 25, 5, 8, shade(TERRA, 0.85))                   # arms
rect(CX + 41, 25, 5, 8, shade(TERRA, 0.85))
rect(CX, 25, 5, 1, shade(TERRA, 1.1))
rect(CX + 41, 25, 5, 1, shade(TERRA, 1.1))
rect(CX + 2, 33, 2, 2, FRAME)                            # legs
rect(CX + 42, 33, 2, 2, FRAME)
rect(CX + 4, 32, 38, 1, shade(TERRA, 0.7))

# ---- a controller floating over the couch
pal = {"w": PAD, "s": shade(PAD, 0.72), "k": FRAME, "g": GREEN, "r": RED, "b": BLUE, "y": YELLOW}
sprite(CX + 13, 9, [
    "..wwwwwwwwwwwwww..",
    ".wwwwwwwwwwwwwwyww",
    "wwkkwwwwwwwwwbwwrw",
    "wwkkwwwwwwwwwwgwww",
    "wwwwwwkwwwwkkwwwww",
    "wwww.kkk..wkkww.ww",
    ".ww...k......ww...",
], pal)
sparkle(CX + 9, 7, BRASS)
for dx in (16, 20, 24):                                  # it hovers: a soft shadow
    put(CX + dx, 19, shade(BG, 1.6))

# ---- the Steam Deck in its dock, cable to the TV
DX = 108
rect(DX, 20, 36, 10, DECK)                               # body
rect(DX + 1, 19, 34, 1, DECK)
rect(DX + 10, 21, 16, 8, DECK_SCR)                       # screen
rect(DX + 10, 21, 16, 1, shade(DECK_SCR, 1.2))
rect(DX + 11, 26, 6, 2, HILL)                            # the same landscape, small
rect(DX + 3, 21, 3, 3, shade(DECK, 1.8))                 # sticks
rect(DX + 30, 21, 3, 3, shade(DECK, 1.8))
rect(DX + 3, 26, 4, 3, shade(DECK, 1.35))                # trackpads
rect(DX + 29, 26, 4, 3, shade(DECK, 1.35))
put(DX + 7, 22, PAD)                                     # buttons
put(DX + 28, 23, PAD)
rect(DX + 6, 30, 24, 2, DOCK)                            # dock
rect(DX + 4, 32, 28, 3, DOCK)
rect(DX + 4, 32, 28, 1, shade(DOCK, 1.35))
put(DX + 28, 33, GREEN)
for x in range(TX + TW + 1, DX + 4, 3):                  # cable along the floor
    put(x, FLOOR - 1, shade(DOCK, 1.3))

# ---- the MacBook, streaming from a cloud
MX = 150
rect(MX + 2, 17, 20, 15, SILVER)                         # lid
rect(MX + 3, 18, 18, 12, rgb("1E2A3A"))                  # screen
rect(MX + 8, 23, 8, 3, CHALK)                            # a cloud on screen
rect(MX + 9, 22, 4, 1, CHALK)
rect(MX + 12, 21, 3, 2, CHALK)
rect(MX + 10, 27, 4, 1, HILL)
rect(MX, 32, 24, 2, SILVER)                              # base
rect(MX, 34, 24, 1, shade(SILVER, 0.7))
rect(MX + 9, 32, 6, 1, shade(SILVER, 0.82))
for i, (x, y) in enumerate(((MX + 21, 11), (MX + 18, 9), (MX + 15, 11))):   # wifi-ish dots
    put(x, y, shade(BLUE, 1.1))
sparkle(MX + 22, 5, shade(BLUE, 1.2), 1)

# ---- wordmark: chunky lowercase, 2-px stems, rows 0-9 (x-height rows 3-9)
G = {
    "w": ["........", "........", "........", "##....##", "##....##", "##.##.##", "##.##.##",
          "##.##.##", "########", ".##..##."],
    "o": ["......", "......", "......", ".####.", "##..##", "##..##", "##..##", "##..##", "##..##",
          ".####."],
    "-": ["....", "....", "....", "....", "....", "####", "####", "....", "....", "...."],
    "c": ["......", "......", "......", ".#####", "##....", "##....", "##....", "##....", "##....",
          ".#####"],
    "u": ["......", "......", "......", "##..##", "##..##", "##..##", "##..##", "##..##", "##..##",
          ".#####"],
    "h": ["##....", "##....", "##....", "#####.", "##..##", "##..##", "##..##", "##..##", "##..##",
          "##..##"],
}
WORD = "wow-couch"
gap = 1
width = sum(max(len(r) for r in G[ch]) for ch in WORD) + gap * (len(WORD) - 1)
WX = 178 + (W - 178 - 4 - width) // 2
WY = 14
shadow = set()
x = WX
for ch in WORD:
    rows = G[ch]
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == "#":
                put(x + i, WY + j, CHALK)
                shadow.add((x + i + 1, WY + j + 1))
    x += max(len(r) for r in rows) + gap
for p in shadow:
    if p not in px:
        px[p] = (46, 44, 42, 255)
couch_x = WX + sum(max(len(r) for r in G[c]) for c in "wow-") + gap * 4
rect(couch_x, WY + 12, x - gap - couch_x, 1, BRASS)

# ---- render
img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
mask = Image.new("L", img.size, 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, W * S - 1, H * S - 1], radius=30, fill=255)
base = Image.new("RGBA", img.size, BG)


def cells(layer, test, color):
    d = ImageDraw.Draw(layer)
    for gy in range(H):
        for gx in range(W):
            if test(gx, gy):
                d.rectangle([gx * S, gy * S, gx * S + S - 1, gy * S + S - 1], fill=color)


# the TV's glow on the room, and a pool of light on the floor under the couch
hx, hy = TX + TW // 2, TY + TH // 2
for r, al in ((30, 8), (24, 10), (18, 12)):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cells(layer, lambda gx, gy, r=r: (gx - hx) ** 2 + (gy - hy) ** 2 <= r * r, (110, 160, 230, al))
    base = Image.alpha_composite(base, layer)
pool = Image.new("RGBA", img.size, (0, 0, 0, 0))
cells(pool, lambda gx, gy: ((gx - (CX + 23)) / 26) ** 2 + ((gy - FLOOR) / 3) ** 2 <= 1,
      (255, 205, 120, 28))
base = Image.alpha_composite(base, pool)

d = ImageDraw.Draw(base)
for (gx, gy), c in px.items():
    d.rectangle([gx * S, gy * S, gx * S + S - 1, gy * S + S - 1], fill=c)
img.paste(base, (0, 0), mask)
img.save(OUT)
print(OUT, img.size)
