#!/usr/bin/env python3
"""生成主屏幕图标：燕麦底色上，一条横线上下的六根柱子（正收益和负收益），和其他几个 app 的图标同一风格。
用法：python3 tools/icons.py  → icons/apple-touch-icon.png（180）、icon-192.png、icon-512.png"""
import pathlib
from PIL import Image, ImageDraw

BG = (242, 237, 229)      # --bg 燕麦
INK = (126, 100, 71)      # --accent
SOFT = (226, 214, 196)    # 负收益的浅底
S = 2048                  # 先画大图再缩小，边缘更平滑
out = pathlib.Path(__file__).resolve().parent.parent / 'icons'
out.mkdir(exist_ok=True)

img = Image.new('RGB', (S, S), BG)
d = ImageDraw.Draw(img)
u = S / 180               # 以 180 像素的设计稿为单位
Y = 94                    # 横线的位置
for i, h in enumerate((30, -22, 44, 18, -34, 52)):
    x = 39 + i * 18
    box = [round(x * u), round(min(Y, Y - h) * u), round((x + 12) * u), round(max(Y, Y - h) * u)]
    d.rectangle(box, fill=INK if h > 0 else SOFT, outline=INK, width=round(2.4 * u))
d.line([(round(32 * u), round(Y * u)), (round(148 * u), round(Y * u))], fill=INK, width=round(4 * u))

for name, size in (('apple-touch-icon.png', 180), ('icon-192.png', 192), ('icon-512.png', 512)):
    img.resize((size, size), Image.LANCZOS).save(out / name, optimize=True)
    print(name)
