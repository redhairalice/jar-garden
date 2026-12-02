"""Gemini 흰 배경 그림 → 투명 WebP (img/<이름>.webp).
사용: python3 tools/cutout.py 그림.png 이름 [flood]
  flood: 테두리에서 이어진 흰색만 지움 (흰 꽃잎, 흰 자갈, 흰 껍질처럼 안쪽에 흰색이 있는 그림)
  기본: 흰색에 가까운 곳을 모두 지움 (잎 사이 틈까지 깨끗하게)"""
import sys, numpy as np
from PIL import Image
def dil(m):
    o = m.copy(); o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]; return o
def grow(seed, allow):
    cur = seed & allow
    while True:
        nxt = cur
        for _ in range(20): nxt = dil(nxt) & allow
        if nxt.sum() == cur.sum(): return cur
        cur = nxt
src, name = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
w = im.min(axis=2); sat = im.max(axis=2) - w
if len(sys.argv) > 3 and sys.argv[3] == 'flood':
    seed = np.zeros(w.shape, bool); seed[0] = seed[-1] = True; seed[:, 0] = seed[:, -1] = True
    bg = grow(seed, (w >= 251) & (sat < 5))
    near = dil(dil(dil(bg))) & ~bg
    a = np.ones(w.shape, np.float32); a[bg] = 0; a[near] = np.clip((255 - w) / 40, 0, 1)[near]
else:
    a = np.clip((250 - w) / 38, 0, 1); a[sat > 28] = 1; a = np.maximum(a, np.clip((sat - 10) / 18, 0, 1))
rgb = im.copy(); m = (a > .05) & (a < 1)
for c in range(3): rgb[..., c][m] = np.clip((im[..., c][m] - 255 * (1 - a[m])) / a[m], 0, 255)
o = Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), 'RGBA')
ys, xs = np.where(np.asarray(o)[..., 3] > 20); o = o.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
o.thumbnail((512, 512), Image.LANCZOS); o.save(f'img/{name}.webp', 'WEBP', quality=88, method=6)
print(name, o.size)
