# -*- coding: utf-8 -*-
"""表紙用の素材を生成する(assets/ に出力済み。元素材を差し替えるときだけ再実行)。
  - logo_lockup_rev.png : 既存ロゴの黒い部分だけを白に置き換えた黒背景用(黄色はそのまま)
  - cover_fv.jpg        : LPのFV写真(src/assets/images/hero/hero-new-background.webp)を
                          右側用に切り出し、暗くして左端を黒へフェードさせたもの
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

# --- 反転ロゴ
im = Image.open(os.path.join(A, "logo_lockup.png")).convert("RGBA")
px = im.load()
for y in range(im.height):
    for x in range(im.width):
        r, g, b, a = px[x, y]
        if a and max(r, g, b) < 110:       # 黒・濃いグレー → 白
            px[x, y] = (255, 255, 255, a)
im.save(os.path.join(A, "logo_lockup_rev.png"))

# --- 表紙の写真(右 137mm x 210mm の比率)
src = Image.open(os.path.join(ROOT, "src", "assets", "images", "hero", "hero-new-background.webp")).convert("RGB")
h = src.height; w = int(h * 137 / 210)
x0 = 1060
ph = src.crop((x0, 0, x0 + w, h))
ph = Image.eval(ph, lambda v: int(v * 0.55))   # 暗くする(文字・黄色を主役にする)
out = Image.new("RGB", ph.size, (17, 17, 17))
mask = Image.new("L", ph.size, 255)
mp = mask.load()
fade = int(ph.width * 0.55)
for x in range(ph.width):
    v = 255 if x >= fade else int(255 * (x / fade) ** 1.6)
    for y in range(ph.height): mp[x, y] = v
out.paste(ph, (0, 0), mask)
out.save(os.path.join(A, "cover_fv.jpg"), quality=90)
print("ok", ph.size)
