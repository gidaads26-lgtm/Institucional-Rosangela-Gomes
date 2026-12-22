#!/usr/bin/env python3
"""Gera og-image.jpg (1200x630), apple-touch-icon.png (180) e favicon-32.png em fonte/gerados/.

Uso: python3 fonte/gerar_imagens.py   (depois rode python3 fonte/build.py para copiar para site/)
Fontes: Fraunces e Public Sans em fonte/fontes-locais/ (as mesmas do site).
"""
import math, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

AQUI = pathlib.Path(__file__).resolve().parent
F = AQUI / "fontes-locais"
OUT = AQUI / "gerados"; OUT.mkdir(exist_ok=True)
VINHO, VINHO_ESC, LUZ, CREME, APOIO = (92, 42, 46), (69, 31, 34), (246, 200, 154), (248, 237, 228), (235, 217, 203)

def fonte(nome, tam): return ImageFont.truetype(str(F / nome), tam)

def tracejado_elipse(d, caixa, cor, largura=3, traco=14, vao=11, ini=0, fim=360):
    x0, y0, x1, y1 = caixa; cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    perim = math.pi * (3 * (rx + ry) - math.sqrt((3 * rx + ry) * (rx + 3 * ry)))
    passo = 360 * (traco + vao) / perim; a = ini
    while a < fim:
        b = min(a + 360 * traco / perim, fim)
        pts = [(cx + rx * math.cos(math.radians(t)), cy + ry * math.sin(math.radians(t))) for t in [a + (b - a) * k / 6 for k in range(7)]]
        d.line(pts, fill=cor, width=largura, joint="curve")
        a += passo

def og():
    W, H, S = 1200, 630, 2
    im = Image.new("RGB", (W * S, H * S), VINHO); d = ImageDraw.Draw(im)
    # foto no centro (o WhatsApp corta o meio em quadrado)
    fw, fh = 330 * S, 430 * S
    foto = ImageOps.exif_transpose(Image.open(AQUI / "fotos" / "hero.jpg")).convert("RGB")
    foto = ImageOps.fit(foto, (fw, fh), centering=(0.5, 0.22))
    mask = Image.new("L", (fw, fh), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, fw, fh), 40 * S, fill=255)
    fx, fy = (W * S - fw) // 2, (H * S - fh) // 2 + 6 * S
    im.paste(foto, (fx, fy), mask)
    tracejado_elipse(d, (fx - 34 * S, fy - 30 * S, fx + fw + 34 * S, fy + fh + 30 * S), LUZ, 3 * S, 14 * S, 11 * S, 200, 520)
    # lado esquerdo: nome e profissão
    nome = fonte("Fraunces-500.ttf", 50 * S); pro = fonte("PublicSans-400.ttf", 21 * S)
    d.text((70 * S, 238 * S), "Rosangela", font=nome, fill=CREME)
    d.text((70 * S, 296 * S), "Gomes", font=nome, fill=CREME)
    d.text((72 * S, 372 * S), "Hipnoterapeuta e", font=pro, fill=APOIO)
    d.text((72 * S, 402 * S), "Terapeuta Integrativa", font=pro, fill=APOIO)
    # lado direito: frase, cidade e selo
    fr = fonte("Fraunces-400.ttf", 30 * S); cid = fonte("PublicSans-400.ttf", 20 * S); selo = fonte("PublicSans-600.ttf", 19 * S)
    x = 820 * S
    for i, l in enumerate(["Cansou de viver", "a mesma história", "com pessoas", "diferentes?"]):
        d.text((x, (190 + i * 40) * S), l, font=fr, fill=CREME)
    d.text((x, 368 * S), "Araraquara/SP e online", font=cid, fill=APOIO)
    t = "Agende pelo WhatsApp"; tw = d.textlength(t, font=selo)
    d.rounded_rectangle((x, 412 * S, x + tw + 44 * S, 462 * S), 25 * S, fill=LUZ)
    d.text((x + 22 * S, 437 * S), t, font=selo, fill=(58, 26, 28), anchor="lm")
    im.resize((W, H), Image.LANCZOS).save(OUT / "og-image.jpg", quality=88)

def icone(tam, nome):
    S = 8; T = tam * S
    im = Image.new("RGBA", (T, T), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, T - 1, T - 1), int(T * .24), fill=VINHO)
    if tam >= 64:
        tracejado_elipse(d, (T * .12, T * .12, T * .88, T * .88), LUZ, int(T * .022), int(T * .06), int(T * .045))
    f = fonte("Fraunces-500.ttf", int(T * (.56 if tam >= 64 else .72)))
    d.text((T / 2, T / 2 + T * .02), "R", font=f, fill=LUZ, anchor="mm")
    im.resize((tam, tam), Image.LANCZOS).save(OUT / nome)

if __name__ == "__main__":
    og(); icone(180, "apple-touch-icon.png"); icone(32, "favicon-32.png")
    print("ok:", [p.name for p in OUT.iterdir()])
