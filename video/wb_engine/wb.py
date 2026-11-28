# 화이트보드 렌더러 (2026-11-27 재작성: 이전 사양 그대로)
# 사용: python3 wb.py <에피소드 폴더> [stills]  → <폴더>/out.mp4
# ep.py: TITLE=(1줄,2줄), ENDNOTE=str|None, LINES=[(키, 음성용 문장, 자막(\n으로 줄바꿈))], pages(E)->{키:[요소...]}
# 요소 시간(t0/t1/until)은 그 줄 음성 길이에 대한 비율.
import os, sys, json, math, subprocess, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops

ENGINE = os.path.dirname(os.path.abspath(__file__))
ASSET = '/home/user/video/wb_assets_hd'
W, H, FPS = 1080, 1920, 30
INK, RED = (34, 34, 40), (214, 48, 49)
B, S = (430, 430), (360, 380)
GAMJA = os.path.join(ENGINE, 'GamjaFlower.ttf')
UI = '/usr/share/fonts/truetype/nanum/NanumSquareB.ttf'
SUB = '/usr/share/fonts/truetype/nanum/NanumSquareRoundB.ttf'
GSCALE = 1.03
_fc = {}
def font(path, size):
    k = (path, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(path, int(size))
    return _fc[k]

def make_board():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = 246 - 10 * (y / H) - 4 * (x / W)
    glare = 5 * np.exp(-((x * 0.6 + y * 0.35 - 900) ** 2) / (2 * 140 ** 2)) + 3 * np.exp(-((x * 0.6 + y * 0.35 - 1500) ** 2) / (2 * 90 ** 2))
    v = np.clip(base + glare, 0, 255)
    arr = np.stack([v, v, v + 2], -1).clip(0, 255).astype(np.uint8)
    return Image.fromarray(arr, 'RGB')
BOARD = make_board()

# ---------- 요소 ----------
def text_el(txt, x, y, size, t0, t1, color=INK, anchor='center'):
    return dict(kind='text', txt=txt, x=x, y=y, size=size, t0=t0, t1=t1, color=color, anchor=anchor)
def img_el(name, x, y, box, t0, t1=None, until=None):
    if isinstance(box, (int, float)): box = (box, box)
    return dict(kind='img', name=name, x=x, y=y, box=box, t0=t0, t1=t1 if t1 is not None else t0 + 0.01, until=until)
def stroke_el(pts, t0, t1, color=RED, width=12):
    return dict(kind='stroke', pts=pts, t0=t0, t1=t1, color=color, width=width)
def arrow(x0, y0, x1, y1, t0, t1, color=INK):
    ang = math.atan2(y1 - y0, x1 - x0); L = 38
    a1 = (x1 - L * math.cos(ang - 0.5), y1 - L * math.sin(ang - 0.5))
    a2 = (x1 - L * math.cos(ang + 0.5), y1 - L * math.sin(ang + 0.5))
    return [stroke_el([(x0, y0), (x1, y1)], t0, t1, color, 10), stroke_el([a1, (x1, y1), a2], t1, t1 + 0.01, color, 10)]
def _tw(txt, size):
    return ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=font(GAMJA, size * GSCALE))
def underline(xa, xb, y, t0, t1, color=RED):
    return stroke_el([(xa, y), (xb, y + 4)], t0, t1, color, 11)
def underline_text(txt, x, y, size, t0, t1, color=RED):
    w = _tw(txt, size); return underline(x - w / 2, x + w / 2, y + size * 0.55, t0, t1, color)
def circle_pts(cx, cy, rx, ry, n=48):
    return [(cx + rx * math.cos(2 * math.pi * i / n - 1.2), cy + ry * math.sin(2 * math.pi * i / n - 1.2)) for i in range(n + 3)]
def circle_text(txt, x, y, size, t0, t1, color=RED):
    w = _tw(txt, size); return stroke_el(circle_pts(x, y + size * 0.05, w / 2 + 40, size * 0.75), t0, t1, color)

_ic = {}
def load_img(name, box):
    k = (name, box)
    if k not in _ic:
        im = Image.open(os.path.join(ASSET, name + '.png')).convert('RGB')
        sc = min(box[0] / im.width, box[1] / im.height)
        _ic[k] = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    return _ic[k]

def draw_el(img, e, p):
    # p = 그 줄 안에서의 진행 비율 (컷 방식: t0 지나면 통째로 보임)
    if p < e['t0']: return
    if e['kind'] == 'img':
        if e.get('until') is not None and p >= e['until']: return
        im = load_img(e['name'], tuple(e['box']))
        x0, y0 = int(e['x'] - im.width / 2), int(e['y'] - im.height / 2)
        region = img.crop((x0, y0, x0 + im.width, y0 + im.height))
        img.paste(ImageChops.multiply(region, im), (x0, y0))
    elif e['kind'] == 'text':
        d = ImageDraw.Draw(img)
        d.text((e['x'], e['y']), e['txt'], font=font(GAMJA, e['size'] * GSCALE), fill=e['color'], anchor='mm' if e['anchor'] == 'center' else 'lm')
    elif e['kind'] == 'stroke':
        d = ImageDraw.Draw(img)
        d.line([tuple(map(float, q)) for q in e['pts']], fill=e['color'], width=e['width'], joint='curve')

def fit(d, txt, path, size, maxw):
    while d.textlength(txt, font=font(path, size)) > maxw and size > 20: size -= 2
    return font(path, size)

def title_band(img, title):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((60, 120, 1020, 330), 34, fill=(20, 20, 24))
    d.text((540, 178), title[0], font=fit(d, title[0], UI, 66, 880), fill=(255, 255, 255), anchor='mm')
    d.text((540, 268), title[1], font=fit(d, title[1], UI, 74, 880), fill=(255, 214, 10), anchor='mm')

def subtitle(img, sub):
    d = ImageDraw.Draw(img)
    lines = sub.split('\n'); size = 46
    while max(d.textlength(l, font=font(SUB, size)) for l in lines) > 900 and size > 24: size -= 2
    f = font(SUB, size); lh = size + 26; y = 1470
    for l in lines:
        tw = d.textlength(l, font=f)
        d.rounded_rectangle((540 - tw / 2 - 22, y - lh / 2 + 4, 540 + tw / 2 + 22, y + lh / 2 - 4), 14, fill=(18, 18, 22))
        d.text((540, y), l, font=f, fill=(255, 255, 255), anchor='mm'); y += lh

def load_ep(ep_dir):
    spec = importlib.util.spec_from_file_location('ep', os.path.join(ep_dir, 'ep.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def build(ep_dir):
    EP = load_ep(ep_dir)
    dur = json.load(open(os.path.join(ep_dir, 'aud', 'dur.json')))
    seq, t = [], 0.3
    for k, _, sub in EP.LINES:
        d = dur[k]; seq.append((k, t, d, sub)); t += d + 0.25
    total = t + 1.0
    E = sys.modules[__name__]
    return EP, seq, EP.pages(E), total

def frame(EP, seq, pages, tt):
    img = BOARD.copy()
    cur = None
    for s in seq:
        if tt >= s[1] - 0.25 or cur is None: cur = s
    k, t0, d, sub = cur
    p = max(0.0, (tt - t0) / d)
    for e in pages.get(k, []):
        if isinstance(e, list):
            for e2 in e: draw_el(img, e2, p)
        else: draw_el(img, e, p)
    title_band(img, EP.TITLE)
    if tt >= t0: subtitle(img, sub)
    last = seq[-1]
    if getattr(EP, 'ENDNOTE', None) and tt >= last[1] + last[2]:
        ImageDraw.Draw(img).text((540, 1640), EP.ENDNOTE, font=font(SUB, 40), fill=(120, 124, 132), anchor='mm')
    return img

def render(ep_dir):
    EP, seq, pages, total = build(ep_dir)
    aud = os.path.join(ep_dir, 'aud'); vout = os.path.join(ep_dir, 'video_only.mp4')
    n = int(total * FPS) + 1
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'medium', vout], stdin=subprocess.PIPE)
    for fi in range(n): p.stdin.write(frame(EP, seq, pages, fi / FPS).tobytes())
    p.stdin.close(); p.wait()
    inputs, filt = [], []
    for i, (k, t0, d, _) in enumerate(seq):
        inputs += ['-i', os.path.join(aud, f'{k}.wav')]; ms = int(t0 * 1000)
        filt.append(f'[{i}]adelay={ms}|{ms}[a{i}]')
    filt.append(''.join(f'[a{i}]' for i in range(len(seq))) + f'amix=inputs={len(seq)}:normalize=0,alimiter=limit=0.95,apad[aout]')
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', *inputs, '-i', vout, '-filter_complex', ';'.join(filt),
                    '-map', f'{len(seq)}:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', os.path.join(ep_dir, 'out.mp4')], check=True)
    print('total', round(total, 2))

def beats(ep_dir):
    EP, seq, pages, total = build(ep_dir)
    shots = [frame(EP, seq, pages, t0 + d * f) for f in (0.3, 0.98) for (k, t0, d, _) in seq]
    n = len(seq); sw, sh = 216, 384
    sheet = Image.new('RGB', (sw * n, sh * 2), 'white')
    for i, im in enumerate(shots): sheet.paste(im.resize((sw, sh)), ((i % n) * sw, (i // n) * sh))
    sheet.save(os.path.join(ep_dir, 'beats.png'))

if __name__ == '__main__':
    ep = os.path.abspath(sys.argv[1])
    sys.modules['wb'] = sys.modules[__name__]
    (beats if len(sys.argv) > 2 and sys.argv[2] in ('stills', 'beats') else render)(ep)
