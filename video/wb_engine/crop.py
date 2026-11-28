# 사용: python3 crop.py 이름 [이름…] — raw_이름.png에서 흰 여백 잘라 이름.png 저장
import sys
from PIL import Image
import numpy as np
A = '/home/user/video/wb_assets_hd'
for n in sys.argv[1:]:
    src = Image.open(f'{A}/raw_{n}.png').convert('RGBA'); im = Image.new('RGB', src.size, (255, 255, 255)); im.paste(src, (0, 0), src); a = np.asarray(im.convert('L')) < 232
    ys, xs = np.where(a); pad = 20
    c = im.crop((max(xs.min()-pad, 0), max(ys.min()-pad, 0), min(xs.max()+pad, im.width), min(ys.max()+pad, im.height)))
    arr = np.asarray(c).astype(int); arr[arr.min(2) > 240] = 255
    Image.fromarray(arr.astype(np.uint8)).save(f'{A}/{n}.png')
