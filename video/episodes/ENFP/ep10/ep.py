# ENFP 새 편 ep10 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  f1: 1119 처음 간 곳에서도 금방 다 친구 ★★★
#  f2: 1303 특이한 사람 보면 반가워서 같이 특이해짐 ★★★
#  f3: 1012 미워하는 게 체질에 안 맞아 "저런 사람이구나" ★★
#  f4: 49 앞뒤가 똑같은 사람 ★★
#  f5: 1009 남이 불편한 걸 못 지나침 ★★
TITLE = ('엔프피가 곁에 있으면', '좋은 이유')
ENDNOTE = '(곁에 한 명쯤 있으면 든든해요)'
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('f1', '[cheerful] 처음 간 곳에서도요, 엔프피는 금방 다 친구가 돼요.', '처음 간 곳에서도요,\n엔프피는 금방 다 친구가 돼요.'),
 ('f2', '[warm] 좀 특이한 사람을 만나도요, 반가워하면서 같이 특이해져 줘요.', '좀 특이한 사람을 만나도요,\n반가워하면서 같이 특이해져 줘요.'),
 ('f3', '[calm] 누굴 미워하는 게 체질에 안 맞아서요, 저런 사람이구나, 하고 넘겨요.', '누굴 미워하는 게 체질에 안 맞아서요,\n"저런 사람이구나" 하고 넘겨요.'),
 ('f4', '[warm] 그리고 앞에서 하는 말이랑 뒤에서 하는 말이 똑같아요.', '그리고 앞에서 하는 말이랑\n뒤에서 하는 말이 똑같아요.'),
 ('f5', '[warm] 무엇보다 옆 사람이 불편한 걸, 그냥 못 지나쳐요.', '무엇보다 옆 사람이 불편한 걸,\n그냥 못 지나쳐요.'),
]
PAGES = [
 ('one', 'f1', '처음 간 곳', '금방 다 친구', 'enfp_centered', 'enfp_n_crowd', '엔프피는'),
 ('duo', 'f2', '특이한 사람', '같이 특이해짐', 'girl_n_enfp_weird', None, 'enfp_n_silly_dance', '반가워'),
 ('one', 'f3', '미워하기?', '"저런 사람이구나"', 'enfp_pouting_angrily_with_puffed', 'enfp_n_shrug', '저런'),
 ('one', 'f4', '앞에서 한 말', '= 뒤에서 한 말', 'enfp_talking_excitedly_with_many', 'enfp_big_carefree_happy_smile', '뒤에서'),
 ('duo', 'f5', '누가 불편해 보임', '그냥 못 지나침', 'girl_hugging_a_pillow_tightly', None, 'enfp_n_umbrella', '그냥'),
]

def _sp(k, s):  # 쪼개는 말이 시작되는 위치(글자 비율)
    t = {a: b for a, b, _ in LINES}[k].split('] ', 1)[1]
    return round(max(0.25, min(0.75, t.index(s) / len(t) - 0.02)), 2)

def _sz(t, base):  # 글자 수에 맞춰 크기 줄이기(가로 약 960px)
    return min(base, int(980 / max(len(t), 1) / 0.92))

def pages(E):
    R, G = E.RED, (110, 110, 120)
    out = {}
    for P in PAGES:
        kind, k = P[0], P[1]
        if kind == 'myth':
            _, _, a, b, p1, p2, s = P; m = _sp(k, s)
            out[k] = [E.text_el('[오해]', 540, 545, 75, 0.0, 0.01, G), E.text_el(a, 540, 645, _sz(a, 115), 0.0, 0.01, G),
                      E.img_el(p1, 540, 1230, E.B, 0.0, until=m),
                      E.text_el('[진짜]', 540, 775, 75, m, m + 0.01, R), E.text_el(b, 540, 880, _sz(b, 130), m, m + 0.01, R),
                      E.img_el(p2, 540, 1230, E.B, m)]
            continue
        a, b = P[2], P[3]
        if kind == 'one':
            p1, p2, s = P[4:7]; m = _sp(k, s)
            els = [E.img_el(p1, 540, 1230, E.B, 0.0, until=m), E.img_el(p2, 540, 1230, E.B, m)]
        elif kind == 'duo':  # 왼쪽 계속(없으면 None), 오른쪽 전→후
            left, r1, r2, s = P[4:8]; m = _sp(k, s)
            els = []
            if left: els.append(E.img_el(left, 300, 1220, E.S, 0.0))
            if r1: els.append(E.img_el(r1, 790, 1220, E.S, 0.0, until=m))
            els.append(E.img_el(r2, 790, 1220, E.S, m))
            if len(P) > 8: els.append(E.img_el(P[8], 300 if not left else 790, 1220, E.S, m))
        elif kind == 'duo2':  # 둘 다 교체
            l1, r1, l2, r2, s = P[4:9]; m = _sp(k, s)
            els = [E.img_el(l1, 300, 1220, E.S, 0.0, until=m), E.img_el(r1, 790, 1220, E.S, 0.0, until=m),
                   E.img_el(l2, 300, 1220, E.S, m), E.img_el(r2, 790, 1220, E.S, m)]
        elif kind == 'duo3':  # 한 명 가운데 → 두 명
            c, l2, r2, s = P[4:8]; m = _sp(k, s)
            els = [E.img_el(c, 540, 1230, E.B, 0.0, until=m), E.img_el(l2, 300, 1220, E.S, m), E.img_el(r2, 790, 1220, E.S, m)]
        out[k] = [E.text_el(a, 540, 610, _sz(a, 130), 0.0, 0.01, G)] + els + [E.text_el(b, 540, 810, _sz(b, 140), m, m + 0.01, R)]
    return out
