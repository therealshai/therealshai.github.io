import random
from px import *

import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

# ---------- shared sprites ----------
CAT = [
    ".k..........k.",
    "kpk........kpk",
    "kppkkkkkkkkppk",
    "k" + "o" * 12 + "k",
    "kooeooooooeook",
    "kopewwnnwwepok",
    "kooowwwwwwoook",
    ".k" + "o" * 10 + "k.",
    "koowwwwwwwwook",
    "kowwwwwwwwwwok",
    "kowwkwwwwkwwok",
    ".kkkkkkkkkkkk.",
]
CAT_PAL = {"k": INK, "o": GINGER, "w": WHITE, "p": PINK, "n": PINK_D, "e": INK}
TAIL_A = ["..kk", ".kok", "kok.", "kok.", "kk.."]
TAIL_B = ["....", "....", "..kk", "kkok", "kkk."]

CLOUD = [
    "......wwww..........",
    "....wwwwwwww..ww....",
    "..wwwwwwwwwwwwwwww..",
    ".wwwwwwwwwwwwwwwwwww",
    "wwwwwwwwwwwwwwwwwwww",
    ".ssssssssssssssssss.",
]
SUN = [
    "...bbbbb...",
    ".bbbbbbbbb.",
    ".bbbbbbbbbb",
    "bbbbbbbbbbb",
    "bbbbbbbbbbb",
    "bbbbbbbbbbb",
    "bbbbbbbbbbb",
    "bbbbbbbbbbb",
    ".bbbbbbbbb.",
    ".bbbbbbbbb.",
    "...bbbbb...",
]

BOOK_COLORS = [SAGE, PINK_D, BUTTER, BLUE, LILAC, SAGE_D, WOOD, PINK]

ANIM_CSS = """
.ta{animation:ta 1.6s steps(1) infinite}
.tb{animation:tb 1.6s steps(1) infinite}
@keyframes ta{0%{opacity:1}50%{opacity:0}}
@keyframes tb{0%{opacity:0}50%{opacity:1}}
.blink{opacity:0;animation:bl 5s steps(1) infinite}
@keyframes bl{0%{opacity:0}90%{opacity:1}95%{opacity:0}}
.cur{animation:cur 1.1s steps(1) infinite}
@keyframes cur{0%{opacity:1}50%{opacity:0}}
.zz{animation:zz 2.4s steps(1) infinite}
.zz2{animation:zz 2.4s steps(1) infinite;animation-delay:-.8s}
.zz3{animation:zz 2.4s steps(1) infinite;animation-delay:-1.6s}
@keyframes zz{0%{opacity:0}33%{opacity:1}100%{opacity:1}}
.steam{animation:st 1.8s steps(1) infinite}
.steam2{animation:st 1.8s steps(1) infinite;animation-delay:-.9s}
@keyframes st{0%{opacity:1}50%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def cat(c, x, y, base_layer=None):
    c.sprite(x, y, CAT, CAT_PAL, base_layer)
    ta, tb = c.new_layer("ta"), c.new_layer("tb")
    c.sprite(x + 14, y + 4, TAIL_A, {"k": INK, "o": GINGER}, ta)
    c.sprite(x + 14, y + 6, TAIL_B, {"k": INK, "o": GINGER}, tb)
    bl = c.new_layer("blink")
    c.set(x + 3, y + 4, GINGER, bl)
    c.set(x + 10, y + 4, GINGER, bl)


def books_row(c, x0, x1, ybase, rng, layer, max_h=7):
    x = x0
    while x < x1 - 2:
        if rng.random() < 0.12:
            x += rng.randint(1, 3)
            continue
        w = rng.choice([2, 2, 3])
        h = rng.randint(max_h - 3, max_h)
        if x + w > x1:
            break
        col = rng.choice(BOOK_COLORS)
        c.rect(x, ybase - h, w, h, col, layer)
        c.hline(x, ybase - h + 1, w, CREAM, layer) if h > 5 and rng.random() < .5 else None
        x += w + (1 if rng.random() < .25 else 0)


# ---------- banner ----------
def banner(night=False):
    sky = ("#28304d", "#323c63", "#414c78") if night else (SKY, SKY2, SKY3)
    txt = CREAM if night else INK
    sub = SAGE_L if night else SAGE_D
    glass = "#ffe3a0" if night else SKY3
    paper = "#d8cbb0" if night else PAPER
    seam = "#cbbd9f" if night else "#e9dbc0"
    W, H = 240, 72
    G = 60  # sidewalk top
    c = Canvas(W, H)
    rng = random.Random(7)
    # sky bands with dithered seams
    for y in range(G):
        for x in range(W):
            if y < 24:
                col = sky[0]
            elif y == 24:
                col = sky[1] if (x + y) % 2 else sky[0]
            elif y < 44:
                col = sky[1]
            elif y == 44:
                col = sky[2] if (x + y) % 2 else sky[1]
            else:
                col = sky[2]
            c.set(x, y, col)
    if night:
        MOON = [r.replace("b", "m") for r in SUN]
        c.sprite(126, 6, MOON, {"m": BUTTER})
        c.rect(130, 6, 7, 1, sky[0]); c.rect(131, 7, 6, 2, sky[0]); c.rect(132, 9, 5, 3, sky[0])
        c.rect(133, 12, 4, 2, sky[0]); c.rect(134, 14, 3, 1, sky[0])
        srng = random.Random(3)
        for k in range(3):
            L = c.new_layer(f"tw{k}")
            for _ in range(9):
                x, y = srng.randint(2, 236), srng.randint(1, 36)
                if 4 < x < 124 and 6 < y < 38:
                    continue
                c.set(x, y, CREAM, L)
                if srng.random() < .3:
                    for dx_, dy_ in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        c.set(x + dx_, y + dy_, "#8f96b8", L)
    else:
        c.sprite(126, 6, SUN, {"b": BUTTER})
    # clouds (behind everything else)
    for cls, cx, cy in (("c1", 10, 6), ("c2", 80, 16)):
        L = c.new_layer(cls)
        c.sprite(cx, cy, CLOUD, {"w": "#59648c" if night else WHITE, "s": sky[1]}, L)
    S = c.new_layer("")  # scene layer above clouds
    # ground
    c.rect(0, G - 2, W, 2, SAGE, S)
    for x in range(0, W, 7):
        c.set(x + rng.randint(0, 3), G - 3, SAGE, S)
    c.rect(0, G, W, H - G, paper, S)
    c.hline(0, G, W, seam, S)
    for x in range(5, W, 16):
        c.vline(x, G + 1, H - G, seam, S)
    c.hline(0, G + 6, W, seam, S)
    # lamp post
    if night:
        for yy in range(20, 34):
            for xx in range(122, 140):
                if (xx - 130) ** 2 + (yy - 26) ** 2 < 40 and (xx + yy) % 2 == 0:
                    c.set(xx, yy, "#6b6a7a", S)
        for xx in range(124, 137):
            if (xx % 2 == 0):
                c.set(xx, G, "#efe0bf", S); c.set(xx + 1, G + 1, "#efe0bf", S)
    c.sprite(128, 24, [".kkk.", "kbbbk", "kbbbk", ".kkk.", "..k.."], {"k": INK, "b": "#fff1b8" if night else BUTTER}, S)
    c.vline(130, 29, G - 31, INK, S)
    c.rect(129, G - 3, 3, 3, INK, S)
    # building
    bx, by, bw = 150, 12, 80
    bh = G - by
    c.rect(bx, by, bw, bh, PINK, S)
    c.vline(bx, by, bh, INK, S); c.vline(bx + bw - 1, by, bh, INK, S)
    c.hline(bx - 1, by, bw + 2, INK, S)
    c.rect(bx - 1, by + 1, bw + 2, 3, WOOD_D, S)
    c.hline(bx - 1, by + 4, bw + 2, INK, S)
    # sign
    label = "BOOKS & COFFEE"
    pts, tw = text_box(label, "tiny")
    sw = tw + 8
    sx = bx + (bw - sw) // 2
    c.frame(sx, by + 7, sw, 11, CREAM, INK, S)
    c.text(sx + 4, by + 10, label, INK, "tiny", S)
    # awning
    ay = by + 20
    c.hline(bx + 1, ay, bw - 2, INK, S)
    for x in range(bx + 1, bx + bw - 1):
        stripe = ((x - bx - 1) // 4) % 2 == 0
        col = SAGE if stripe else CREAM
        c.vline(x, ay + 1, 5, col, S)
        k = (x - bx - 1) % 4
        if k in (1, 2):
            c.set(x, ay + 6, col, S)
        c.set(x, ay + 6 if k in (1, 2) else ay + 5, col, S)
        c.set(x, ay + 7 if k in (1, 2) else ay + 6, INK, S)
    # window with shelves of books
    wx, wy, ww, wh = bx + 6, by + 24, 38, 21
    c.frame(wx, wy, ww, wh, glass, INK, S)
    c.rect(wx, wy + 1, 1, wh - 2, INK, S)
    c.hline(wx + 1, wy + 10, ww - 2, WOOD, S)
    c.hline(wx + 1, wy + 19, ww - 2, WOOD, S)
    books_row(c, wx + 2, wx + ww - 2, wy + 10, rng, S)
    books_row(c, wx + 2, wx + ww - 2, wy + 19, rng, S)
    for i in range(3):
        c.set(wx + ww - 5 + i, wy + 2 + i, WHITE, S)
    c.hline(wx - 1, wy + wh, ww + 2, WOOD_D, S)  # sill
    # door
    dx, dy, dw = bx + 51, by + 24, 23
    c.rect(dx, dy, dw, G - dy, SAGE_D, S)
    c.hline(dx, dy, dw, INK, S); c.vline(dx, dy, G - dy, INK, S); c.vline(dx + dw - 1, dy, G - dy, INK, S)
    c.frame(dx + 3, dy + 3, dw - 6, 9, glass, INK, S)
    pts, tw = text_box("OPEN", "tiny")
    c.frame(dx + (dw - tw - 4) // 2, dy + 12, tw + 4, 9, CREAM, INK, S)
    c.text(dx + (dw - tw - 4) // 2 + 2, dy + 14, "OPEN", PINK_D, "tiny", S)
    c.rect(dx + dw - 5, G - 3, 2, 1, BUTTER, S)
    # plant pot outside
    POT = [
        "..g.g...",
        ".gg.gg.g",
        "g.ggg.gg",
        ".gggggg.",
        "..gGGg..",
        "kkkkkkkk",
        ".rrrrrr.",
        ".rrrrrr.",
        "..rrrr..",
    ]
    c.sprite(139, G - 9, POT, {"g": SAGE, "G": SAGE_D, "k": INK, "r": PINK_D}, S)
    # cat on the pavement
    cat(c, 168, G - 11, S)
    # text block
    c.text(10, 7, "hi, i'm", txt, "body", S, scale=2)
    c.text(12, 22, "SHAISTA", PINK_D, "big", S, scale=2)
    c.text(10, 20, "SHAISTA", txt, "big", S, scale=2)
    c.text(10, 40, "backend + data + applied ai", sub, "body", S)
    w = c.text(10, 49, "bengaluru, india", txt, "body", S)
    cur = c.new_layer("cur")
    c.rect(10 + w + 2, 49, 3, 5, PINK_D, cur)
    css = ANIM_CSS + """
.c1{animation:dr 48s steps(240) infinite}
.c2{animation:dr 64s steps(240) infinite;animation-delay:-30s}
@keyframes dr{0%{transform:translateX(-90px)}100%{transform:translateX(250px)}}
.tw0{animation:tw 3s steps(1) infinite}.tw1{animation:tw 3s steps(1) infinite;animation-delay:-1s}.tw2{animation:tw 3s steps(1) infinite;animation-delay:-2s}
@keyframes tw{0%{opacity:1}60%{opacity:.25}}
"""
    return c.svg(4, css, "Pixel art: hi, I'm Shaista, backend + data + ai, Bengaluru. A little book and coffee shop with a ginger cat outside.")


# ---------- bookshelf ----------
MUG = [
    "kkkkkkkkk..",
    "kcccccccckk",
    "kpppppppk.k",
    "kpppppppk.k",
    "kpppppppkk.",
    ".kpppppk...",
    "..kkkkk....",
]


def bookshelf():
    stack = [
        ("Designing Data-Intensive Applications", SAGE, CREAM, 6),
        ("Hands-On Machine Learning", BLUE, INK, 2),
        ("The Ocean Would Paint Me Blue", PINK_D, CREAM, 8),
        ("More Days at the Morisaki Bookshop", BUTTER, INK, 4),
    ]
    widths = [text_box(t, "body")[1] + 14 for t, *_ in stack]
    right = max(x + w for (_, _, _, x), w in zip(stack, widths)) + 6
    W, H = right + 44, 58
    c = Canvas(W, H)
    c.frame(0, 0, W, H, CREAM, INK)
    tw = c.text(8, 7, "on my nightstand", INK, "body")
    c.hline(8, 14, tw, PINK_D)
    y = 18
    for (title, col, tcol, x0), bw in zip(stack, widths):
        x0 += 6
        c.rect(x0, y, bw, 9, col)
        c.hline(x0, y, bw, INK); c.hline(x0, y + 8, bw, INK)
        c.vline(x0 - 1, y + 1, 7, INK); c.vline(x0 + bw, y + 1, 7, INK)
        c.vline(x0 + 3, y + 1, 7, INK)
        c.text(x0 + 7, y + 2, title, tcol, "body")
        y += 8
    shelf_y = y + 1
    c.rect(4, shelf_y, W - 8, 3, WOOD)
    c.hline(4, shelf_y + 3, W - 8, WOOD_D)
    mx = W - 22
    c.sprite(mx, shelf_y - 7, MUG, {"k": INK, "p": PINK, "c": WOOD_D})
    s1, s2 = c.new_layer("steam"), c.new_layer("steam2")
    for i, d in enumerate([0, 1, 0, -1]):
        c.set(mx + 3 + d, shelf_y - 9 - i, "#cfc4b0", s1)
        c.set(mx + 6 - d, shelf_y - 9 - i, "#cfc4b0", s2)
    PL = [".g.g.", "gg.gg", ".ggg.", "kkkkk", ".rrr.", ".rrr."]
    c.sprite(W - 32, shelf_y - 6, PL, {"g": SAGE, "k": INK, "r": WOOD})
    return c.svg(4, ANIM_CSS, "Currently reading: Designing Data-Intensive Applications, Hands-On Machine Learning, The Ocean Would Paint Me Blue, More Days at the Morisaki Bookshop")


# ---------- hobbies ----------
ICONS = {
    "books": ([
        "................",
        "..kkkkkk.kkkkkk.",
        ".kwwwwwwkwwwwwwk",
        ".kwllllwkwllllwk",
        ".kwwwwwwkwwwwwwk",
        ".kwllllwkwllllwk",
        ".kwwwwwwkwwwwwwk",
        ".kwlllwwkwlllwwk",
        ".kwwwwwwkwwwwwwk",
        ".kwllllwkwllllwk",
        ".kwwwwwwkwwwwwwk",
        ".kkkkkkkkkkkkkkk",
        ".kssssssssssssk.",
        "..kkkkkkkkkkkk..",
        "................",
        "................",
    ], {"k": INK, "w": CREAM, "l": "#cfc4b0", "s": SAGE}),
    "cafés": ([
        "....g...g.......",
        "...g...g........",
        "....g...g.......",
        "...g...g........",
        "................",
        ".kkkkkkkkkk.....",
        ".kccccccccckkk..",
        ".kppppppppk..k..",
        ".kppppppppk..k..",
        ".kppwpppppk.k...",
        ".kppppppppkk....",
        "..kppppppk......",
        "...kkkkkk.......",
        "kkkkkkkkkkkkk...",
        ".kkkkkkkkkkk....",
        "................",
    ], {"k": INK, "p": PINK, "c": WOOD_D, "w": WHITE, "g": "#cfc4b0"}),
    "dancing": ([
        "................",
        "..........kk....",
        "..........kgk...",
        "..........k.kk..",
        "..........k..k..",
        "..........k.....",
        "..........k.....",
        "...kkk....k.....",
        "..kpppk...k.....",
        ".kpppppk..k.....",
        "kppwpppkkkk.....",
        "kpppppk..kk.....",
        "kkkkkkk.kppk....",
        "........kppk....",
        ".........kk.....",
        "................",
    ], {"k": INK, "p": PINK_D, "w": WHITE, "g": SAGE}),
    "travel": ([
        "................",
        "........kk......",
        ".......kbbk.....",
        ".......kbbk.....",
        "...kkkkkbbkkkkk.",
        "..kbbbbbbbbbbbbk",
        "..kbbbbbbbbbbbbk",
        "...kkkkkbbkkkkk.",
        ".......kbbk.....",
        ".......kbbk.....",
        "......kbbbbk....",
        ".....kkkkkkkk...",
        "................",
        "..s....s....s...",
        ".sss..sss..sss..",
        "................",
    ], {"k": INK, "b": BLUE, "s": "#cfc4b0"}),
    "art": ([
        "................",
        "....kkkkkkk.....",
        "..kkwwwwwwwkk...",
        ".kwwpwwwbwwwwk..",
        "kwwpppwbbbwwwwk.",
        "kwwwpwwwbwwyywk.",
        "kwwwwwwwwwyyyyk.",
        "kwggwwkkwwwyywk.",
        "kwgggwk.kwwwwk..",
        "kwwggwwkkwwwwk..",
        ".kwwwwwwwwwkk...",
        "..kkwwwwwkk.....",
        "....kkkkk.......",
        "................",
        "................",
        "................",
    ], {"k": INK, "w": CREAM, "p": PINK_D, "b": BLUE, "y": BUTTER, "g": SAGE}),
}


def hobbies():
    names = list(ICONS)
    cell = 40
    W, H = cell * len(names) + 8, 38
    c = Canvas(W, H)
    c.frame(0, 0, W, H, CREAM, INK)
    for i, n in enumerate(names):
        rows, pal = ICONS[n]
        x = 4 + i * cell + (cell - 16) // 2
        c.sprite(x, 6, rows, pal)
        pts, tw = text_box(n, "body")
        c.text(4 + i * cell + (cell - tw) // 2, 27, n, INK, "body")
    return c.svg(4, "", "Off screen: books, cafés, dancing, travel, art")


# ---------- buttons ----------
def button(label, fill, fg=INK):
    pts, tw = text_box(label, "body")
    W, H = tw * 2 + 16, 18
    c = Canvas(W, H)
    c.frame(1, 1, W - 1, H - 1, INK, INK)       # shadow
    c.frame(0, 0, W - 1, H - 1, fill, INK)
    c.hline(2, 1, W - 5, WHITE)                  # highlight
    c.text(7, 4, label, fg, "body", scale=2)
    return c.svg(2, "", label)


# ---------- footer ----------
def footer():
    W, H = 150, 36
    c = Canvas(W, H)
    c.frame(0, 0, W, H, CREAM, INK)
    sleepy = [r.replace("e", "o") if i == 4 else r for i, r in enumerate(CAT)]
    c.sprite(8, 20, sleepy, CAT_PAL)
    c.sprite(22, 26, TAIL_B[2:], {"k": INK, "o": GINGER})
    c.hline(4, 32, 30, "#e2d2b3")
    for cls, (x, y, s) in zip(("zz", "zz2", "zz3"), [(24, 14, "z"), (29, 9, "z"), (34, 4, "Z")]):
        c.text(x, y + 1, s, SAGE_D, "body", c.new_layer(cls))
    c.text(46, 8, "thanks for", INK, "body", scale=2)
    c.text(46, 21, "stopping by", INK, "body", scale=2)
    return c.svg(3, ANIM_CSS, "A ginger cat napping. Thanks for stopping by.")


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    files = {
        "banner.svg": banner(),
        "banner-night.svg": banner(True),
        "bookshelf.svg": bookshelf(),
        "hobbies.svg": hobbies(),
        "btn-linkedin.svg": button("linkedin", SAGE_L),
        "btn-resume.svg": button("resume", BUTTER),
        "btn-website.svg": button("my website", PINK),
        "btn-email.svg": button("say hi", SKY),
        "footer.svg": footer(),
    }
    for n, s in files.items():
        open(f"{OUT}/{n}", "w").write(s)
        print(n, len(s))


# ---------- project icons (website) ----------
PROJECT_ICONS = {
    "icon-xray": ([
        "................",
        ".......kk.......",
        ".......kk.......",
        "...kkk.kk.kkk...",
        "..kpppkkkkpppk..",
        ".kppppk..kppppk.",
        ".kpwppk..kppwpk.",
        ".kppppk..kppppk.",
        "kpppppk..kpppppk",
        "kppwppk..kppwppk",
        "kpppppk..kpppppk",
        "kppppk....kppppk",
        ".kkkk......kkkk.",
        "................",
        "................",
        "................",
    ], {"k": INK, "p": PINK, "w": WHITE}),
    "icon-db": ([
        "................",
        "....kkkkkkkk....",
        "..kkbbbbbbbbkk..",
        ".kbbbbbbbbbbbbk.",
        ".kkbbbbbbbbbbkk.",
        ".kbkkkkkkkkkkbk.",
        ".kbwbbbbbbbbbbk.",
        ".kkbbbbbbbbbbkk.",
        ".kbkkkkkkkkkkbk.",
        ".kbwbbbbbbbbbbk.",
        ".kbwbbbbbbbbbbk.",
        "..kkbbbbbbbbkk..",
        "....kkkkkkkk....",
        "................",
        "................",
        "................",
    ], {"k": INK, "b": BLUE, "w": WHITE}),
    "icon-ghost": ([
        "................",
        ".....kkkkkk.....",
        "....kwwwwwwk....",
        "...kwwwwwwwwk...",
        "..kwwwwwwwwwwk..",
        "..kwwkwwwwkwwk..",
        "..kwwkwwwwkwwk..",
        "..kwpwwwwwwpwk..",
        "..kwwwwkkwwwwk..",
        "..kwwwwwwwwwwk..",
        "..kwwwwwwwwwwk..",
        "..kwkwwkkwwkwk..",
        "..kk.kk..kk.kk..",
        "................",
        "................",
        "................",
    ], {"k": INK, "w": WHITE, "p": PINK}),
    "icon-cal": ([
        "...kk......kk...",
        ".kkkkkkkkkkkkkk.",
        ".kppppppppppppk.",
        ".kppppppppppppk.",
        ".kkkkkkkkkkkkkk.",
        ".kwwwwwwwwwwwwk.",
        ".kwkwwkwwkwwkwk.",
        ".kwwwwwwwwwwwwk.",
        ".kwkwwkwwgwwkwk.",
        ".kwwwwwwwwwwwwk.",
        ".kwkwwkwwkwwwwk.",
        ".kwwwwwwwwwwwwk.",
        ".kkkkkkkkkkkkkk.",
        "................",
        "................",
        "................",
    ], {"k": INK, "p": SAGE, "w": CREAM, "g": PINK_D}),
}


def project_icons():
    out = {}
    for name, (rows, pal) in PROJECT_ICONS.items():
        c = Canvas(16, 14)
        c.sprite(0, 0, rows[:14], pal)
        out[name + ".svg"] = c.svg(4, "", "")
    return out


if __name__ == "__main__":
    for n, s in project_icons().items():
        open(f"{OUT}/{n}", "w").write(s)
