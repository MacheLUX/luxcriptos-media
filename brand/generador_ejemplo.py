import sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = sys.argv[1]
OUT = sys.argv[2]
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SB = "/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf"
R = "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf"
WHITE = (255, 255, 255)
CYAN = (64, 200, 255)
GREY = (190, 205, 225)


def font(p, s):
    try:
        return ImageFont.truetype(p, s)
    except OSError:
        return ImageFont.truetype(B, s)


def background(w, h):
    import random
    random.seed(w * h)
    img = Image.new("RGB", (w, h))
    px = img.load()
    for yy in range(h):
        t = yy / h
        c = (int(4 + 8 * t), int(10 + 22 * t), int(26 + 50 * t))
        for xx in range(w):
            px[xx, yy] = c
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((w * 0.35, h * 0.55, w * 1.4, h * 1.25), fill=(0, 70, 160))
    gd.ellipse((-w * 0.5, -h * 0.25, w * 0.5, h * 0.3), fill=(0, 40, 110))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.blend(img, Image.composite(glow, img, Image.new("L", (w, h), 255)), 0.55)
    d = ImageDraw.Draw(img)
    for gx in range(0, w, 90):
        d.line((gx, 0, gx, h), fill=(18, 34, 64), width=1)
    for gy in range(0, h, 90):
        d.line((0, gy, w, gy), fill=(18, 34, 64), width=1)
    # velas tenues en la parte de abajo
    p = h * 0.82
    for cx in range(40, w, 46):
        o = p + random.uniform(-30, 30)
        c = o + random.uniform(-45, 45)
        hi, lo = min(o, c) - random.uniform(5, 25), max(o, c) + random.uniform(5, 25)
        col = (20, 110, 140) if c < o else (40, 60, 110)
        d.line((cx, hi, cx, lo), fill=col, width=2)
        d.rectangle((cx - 9, min(o, c), cx + 9, max(o, c) + 2), fill=col)
        p = c
    return img


def logo(img, cx, cy, d):
    lg = Image.open(f"{REPO}/brand/logo_lux.png").convert("RGBA")
    s = min(lg.size)
    lg = lg.crop(((lg.width - s) // 2, (lg.height - s) // 2, (lg.width + s) // 2, (lg.height + s) // 2)).resize((d, d))
    m = Image.new("L", (d, d), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d - 1, d - 1), fill=255)
    dr = ImageDraw.Draw(img)
    ring = 10
    dr.ellipse((cx - d // 2 - ring, cy - d // 2 - ring, cx + d // 2 + ring, cy + d // 2 + ring), fill=CYAN)
    img.paste(lg, (cx - d // 2, cy - d // 2), m)


def wrap(dr, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if dr.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(dr, x, y, text, f, fill, maxw, gap=1.18):
    for ln in wrap(dr, text, f, maxw):
        dr.text((x, y), ln, font=f, fill=fill)
        y += int(f.size * gap)
    return y


def pill(dr, cx, y, text, f):
    tw = dr.textlength(text, font=f)
    pad = 34
    dr.rounded_rectangle((cx - tw / 2 - pad, y, cx + tw / 2 + pad, y + f.size + 36), radius=40, outline=CYAN, width=4)
    dr.text((cx - tw / 2, y + 14), text, font=f, fill=WHITE)


def story():
    W, H = 1080, 1920
    img = background(W, H)
    dr = ImageDraw.Draw(img)
    logo(img, W // 2, 300, 190)
    y = 560
    dr.text((90, y), "TIP DE GESTIÓN DE RIESGO", font=font(SB, 44), fill=CYAN)
    y += 110
    y = block(dr, 90, y, "Antes de entrar, decidí dónde está tu stop loss.", font(B, 96), WHITE, W - 180)
    y += 60
    y = block(dr, 90, y, "Si no sabés dónde salir si te equivocás, todavía no es momento de entrar.", font(R, 52), GREY, W - 180, 1.35)
    y += 80
    dr.rectangle((90, y, 250, y + 8), fill=CYAN)
    y += 60
    block(dr, 90, y, "¿Vos ya lo definís antes de operar?", font(SB, 56), WHITE, W - 180)
    pill(dr, W // 2, 1690, "luxcriptos.com", font(SB, 48))
    img.save(f"{OUT}/historia.jpg", quality=92)


SLIDES = [
    ("GUARDALO PARA DESPUÉS", "3 errores al marcar soportes y resistencias", "y cómo evitarlos. Deslizá para ver >>"),
    ("ERROR 1", "Marcar una línea exacta", "Un soporte es una zona, no un número. Marcá el rango donde el precio reaccionó varias veces."),
    ("ERROR 2", "Mirar una sola temporalidad", "Primero buscá las zonas en 4H o diario. Después bajá a 15M o 5M para afinar la entrada."),
    ("ERROR 3", "Creer que siempre aguanta", "Un soporte se puede romper. Poné el stop loss del otro lado de la zona y definí cuánto arriesgás antes de entrar."),
    ("LUX IA", "Marca las zonas en tu gráfico y te explica por qué", "La decisión siempre es tuya. Seguinos y comentá LUX."),
]


def carousel():
    W, H = 1080, 1350
    for i, (tag, title, body) in enumerate(SLIDES, 1):
        img = background(W, H)
        dr = ImageDraw.Draw(img)
        logo(img, 150, 150, 110)
        dr.text((W - 150, 128), f"{i}/{len(SLIDES)}", font=font(SB, 40), fill=GREY)
        y = 360 if i > 1 else 330
        dr.text((90, y), tag, font=font(SB, 44), fill=CYAN)
        y += 100
        y = block(dr, 90, y, title, font(B, 104 if i == 1 else 88), WHITE, W - 180)
        y += 50
        dr.rectangle((90, y, 250, y + 8), fill=CYAN)
        y += 60
        block(dr, 90, y, body, font(R, 50), GREY, W - 180, 1.4)
        pill(dr, W // 2, 1180, "luxcriptos.com", font(SB, 42))
        img.save(f"{OUT}/carrusel_{i}.jpg", quality=92)


story()
carousel()
print("ok")
