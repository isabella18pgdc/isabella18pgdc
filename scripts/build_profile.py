"""
Monta a seção de projetos do perfil a partir do projects.json.
Gera os cards (en + pt) e reescreve "Projetos em destaque" / "Featured projects"
e os <details> nos dois READMEs, tudo na minha estética.

Como usar:
  1. Edito o projects.json (acrescento ou mudo um projeto).
  2. Rodo:  python scripts/build_profile.py
  3. Confiro no preview e faço o commit.

Precisa só do Pillow e do numpy:
  pip install pillow numpy
"""
import json, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ICONS = os.path.join(ROOT, "assets", "card-icons")
FLOWERS = os.path.join(ROOT, "assets", "card-flowers")
OUT = os.path.join(ROOT, "assets", "projects")
MONO = os.path.join(HERE, "fonts", "JetBrainsMono-Regular.ttf")
BOLD = os.path.join(HERE, "fonts", "JetBrainsMono-Bold.ttf")
CORNER = os.path.join(FLOWERS, "corner.jpg")
VERT = os.path.join(FLOWERS, "vertical.jpg")

def hexc(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
BG = hexc("16131F"); BG2 = hexc("2A2330"); PINK = hexc("F0D9E4")
ROSE = hexc("C1A0AC"); MOON = hexc("806C79"); PLUM = hexc("4A3F4B")

def flower(path, tint, size, alpha):
    g = Image.open(path).convert("L").resize(size, Image.LANCZOS)
    a = np.asarray(g).astype(float) / 255
    a = np.where(a < 0.08, 0, a) * alpha
    arr = np.zeros((size[1], size[0], 4), np.uint8)
    arr[..., :3] = tint
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def load_icon(name, size):
    im = Image.open(os.path.join(ICONS, name + ".png")).convert("RGBA")
    return im.resize((size, size), Image.LANCZOS)

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def card(num, title, kind, desc, icon_name, tags, out_path, word):
    W, H = 900, 820; top = 380
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    x = np.linspace(0, 1, W)[None, :, None]; y = np.linspace(0, 1, top)[:, None, None]
    t = np.clip(.6 * x + .4 * y, 0, 1)
    band = Image.fromarray((np.array(PLUM) * (1 - t) + np.array(BG2) * t).astype(np.uint8), "RGB").convert("RGBA")
    band.alpha_composite(flower(CORNER, PINK, (360, 395), 0.55), (W - 350, -15))
    band.alpha_composite(flower(VERT, PINK, (150, 300), 0.35), (10, 40))
    ic = load_icon(icon_name, 190); band.alpha_composite(ic, ((W - 190) // 2, (top - 190) // 2 + 10))
    m = Image.new("L", (W, top), 0); ImageDraw.Draw(m).rounded_rectangle((16, 16, W - 16, top + 60), radius=30, fill=255)
    im.paste(band, (0, 0), m)
    d.line((16, top, W - 16, top), fill=MOON, width=2)
    d.rounded_rectangle((16, 16, W - 16, H - 16), radius=30, outline=MOON, width=3)
    f_s = ImageFont.truetype(MONO, 22); lab = f"PROJECT / {num:02d}"; w = d.textlength(lab, font=f_s)
    d.rounded_rectangle((40, 40, 40 + w + 32, 82), radius=21, fill=BG + (255,), outline=ROSE, width=2)
    d.text((56, 47), lab, font=f_s, fill=ROSE)
    fs = 46
    while d.textlength(title, font=ImageFont.truetype(BOLD, fs)) > W - 90: fs -= 2
    d.text((44, top + 34), title, font=ImageFont.truetype(BOLD, fs), fill=PINK)
    d.text((46, top + 100), kind, font=ImageFont.truetype(BOLD, 20), fill=ROSE)
    f_d = ImageFont.truetype(MONO, 25); yy = top + 144
    for ln in wrap(d, desc, f_d, W - 92): d.text((46, yy), ln, font=f_d, fill=PINK); yy += 36
    f_p = ImageFont.truetype(MONO, 21); xx = 46; yy = top + 144 + 3 * 36 + 22
    for tg in tags:
        tw = d.textlength(tg, font=f_p)
        if xx + tw + 32 > W - 46: break
        d.rounded_rectangle((xx, yy, xx + tw + 32, yy + 42), radius=21, fill=PLUM, outline=MOON, width=2)
        d.text((xx + 16, yy + 8), tg, font=f_p, fill=PINK); xx += tw + 32 + 12
    f_b = ImageFont.truetype(BOLD, 22); bt = word + "  ->"; bw = d.textlength(bt, font=f_b)
    by = yy + 66
    d.rounded_rectangle((46, by, 46 + bw + 40, by + 46), radius=23, fill=ROSE); d.text((66, by + 9), bt, font=f_b, fill=BG)
    mk = Image.new("L", (W, H), 0); ImageDraw.Draw(mk).rounded_rectangle((15, 15, W - 15, H - 15), radius=31, fill=255)
    im.putalpha(mk); im.save(out_path, optimize=True)

def grid_md(projects, lang):
    rows = []
    for i in range(0, len(projects), 2):
        imgs = "\n".join(
            f'  <a href="{p["repo"]}"><img src="assets/projects/{p["name"]}-{lang}.png" alt="{p["name"]}" width="49%"></a>'
            for p in projects[i:i + 2])
        rows.append('<p align="center">\n' + imgs + '\n</p>')
    return "\n".join(rows)

def details_md(projects, lang, word):
    blocks = []
    for p in projects:
        bullets = "\n".join("- " + b for b in p[lang]["details"])
        blocks.append(f"<details>\n<summary><b>{p['name']}</b> · {word}</summary>\n\n{bullets}\n\n</details>")
    return "\n\n".join(blocks)

def rebuild(path, projects, lang, heading, word):
    text = open(path, encoding="utf-8").read()
    section = f"## {heading}\n\n{grid_md(projects, lang)}\n\n{details_md(projects, lang, word)}\n"
    pat = re.compile(r"## " + re.escape(heading) + r".*?(?=\n## |\Z)", re.S)
    if not pat.search(text):
        raise SystemExit(f"Seção '## {heading}' não encontrada em {os.path.basename(path)}")
    open(path, "w", encoding="utf-8").write(pat.sub(section, text))

def main():
    projects = json.load(open(os.path.join(ROOT, "projects.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    for i, p in enumerate(projects, 1):
        card(i, p["name"], p["en"]["kind"], p["en"]["desc"], p["icon"], p["en"]["tags"],
             os.path.join(OUT, f"{p['name']}-en.png"), "View repository")
        card(i, p["name"], p["pt"]["kind"], p["pt"]["desc"], p["icon"], p["pt"]["tags"],
             os.path.join(OUT, f"{p['name']}-pt.png"), "Ver repositório")
    rebuild(os.path.join(ROOT, "README.md"), projects, "en", "Featured projects", "details")
    rebuild(os.path.join(ROOT, "README.pt-BR.md"), projects, "pt", "Projetos em destaque", "detalhes")
    print(f"Pronto: {len(projects)} projetos, {len(projects) * 2} cards gerados e os dois READMEs atualizados.")

if __name__ == "__main__":
    main()
