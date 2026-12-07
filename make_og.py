from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
BG = (14, 16, 19)
INK = (243, 240, 234)
MUTED = (156, 151, 141)
DIM = (110, 106, 99)
ACC = (201, 169, 110)

base = Image.new("RGB", (W, H), BG)

# warm glow top right
glow = Image.new("L", (W, H), 0)
gd = ImageDraw.Draw(glow)
gd.ellipse([760, -260, 1360, 300], fill=120)
glow = glow.filter(ImageFilter.GaussianBlur(120))
base.paste(Image.new("RGB", (W, H), (48, 38, 26)), (0, 0), glow)

# cool glow bottom left
glow2 = Image.new("L", (W, H), 0)
gd2 = ImageDraw.Draw(glow2)
gd2.ellipse([-260, 420, 460, 900], fill=90)
glow2 = glow2.filter(ImageFilter.GaussianBlur(120))
base.paste(Image.new("RGB", (W, H), (32, 40, 46)), (0, 0), glow2)

d = ImageDraw.Draw(base)

def f(path, size):
    return ImageFont.truetype(path, size)

SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"

def tracked(draw, xy, text, font, fill, spacing=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + spacing
    return x

# brand
tracked(d, (84, 52), "YANGKIM", f(SANS, 22), INK, 5)
tracked(d, (84, 86), "STUDIO · GONGJU", f(SANS, 12), DIM, 4)

# eyebrow
d.line([84, 196, 136, 196], fill=ACC, width=1)
tracked(d, (152, 186), "YANGKIM STUDIO · 공주 · 충남", f(SANS, 15), ACC, 2)

# headline
lines = [
    ("좋은 정책도,", None),
    ("정성껏 만든 지역 상품도", None),
    ("사람에게 닿지 않으면", None),
    ("없는 것과 같습니다.", "없는 것"),
]
fnt = f(SANS, 56)
x0, y0, lh = 84, 238, 80
for i, (line, hl) in enumerate(lines):
    y = y0 + i * lh
    if not hl:
        d.text((x0, y), line, font=fnt, fill=INK)
    else:
        parts = line.split(hl)
        cur = x0
        d.text((cur, y), parts[0], font=fnt, fill=INK)
        cur += d.textlength(parts[0], font=fnt)
        d.text((cur, y), hl, font=fnt, fill=ACC)
        cur += d.textlength(hl, font=fnt)
        d.text((cur, y), parts[1], font=fnt, fill=INK)

# sub
d.text((84, 566), "관공서와 지역 브랜드의 홍보를 사진·영상·AI로 푸는 공주·충남의 스튜디오", font=f(SANS, 20), fill=MUTED)

# bottom right tag
tracked(d, (846, 588), "PUBLIC · LOCAL · VISUAL", f(SANS, 12), DIM, 3)

base.save("og.png", optimize=True)
print("saved", base.size)
