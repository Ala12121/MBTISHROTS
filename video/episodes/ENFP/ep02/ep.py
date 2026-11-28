# ENFP 새 편 ep02 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  m1: 1205 들뜨면 말실수 ★★★
#  m2: 1205 집 가서 곱씹음 ★★★
#  m3: 1205 먼저 사과, 말은 0.1초 반성은 3시간 ★★★
#  m4: 1302 준비한 개그는 노잼, 툭 던진 말에 빵 ★★(해외 → ~래요)
#  m5: 1303 이상한 사람 보면 내가 더 이상하게 ★★★
TITLE = ('엔프피', '말실수 특')
ENDNOTE = None
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('m1', '[playful] 엔프피는 신나면요, 말이 생각보다 먼저 출발해요.', '엔프피는 신나면요,\n말이 생각보다 먼저 출발해요.'),
 ('m2', '[calm] 그리고 집에 와서요, 그 한마디를 밤새 다시 돌려 봐요.', '그리고 집에 와서요,\n그 한마디를 밤새 다시 돌려 봐요.'),
 ('m3', '[warm] 결국 다음 날 먼저 사과해요. 말은 영 점 일 초, 반성은 세 시간이에요.', '결국 다음 날 먼저 사과해요.\n말은 0.1초, 반성은 3시간이에요.'),
 ('m4', '[playful] 웃기려고 준비한 말은 조용한데요, 그냥 툭 던진 말에 다 빵 터진대요.', '웃기려고 준비한 말은 조용한데요,\n그냥 툭 던진 말에 다 빵 터진대요.'),
 ('m5', '[cheerful] 그리고 좀 이상한 사람을 만나면요, 그 사람 안 민망하게 내가 더 이상해져요.', '그리고 좀 이상한 사람을 만나면요,\n그 사람 안 민망하게 내가 더 이상해져요.'),
]
PAGES = [
 ('one', 'm1', '신남 ON', '말이 먼저 출발', 'enfp_talking_excitedly_with_many', 'enfp_n_mouth_cover', '말이'),
 ('one', 'm2', '집 도착', '밤새 다시 재생', 'enfp_lying_in_bed_at', 'enfp_n_blanket_kick', '그 한마디'),
 ('one', 'm3', '말은 0.1초', '반성은 3시간', 'enfp_n_bow_sorry', 'enfp_sitting_wrapped_in_a2', '말은'),
 ('duo', 'm4', '준비한 개그', '툭 던진 말이 터짐', None, 'enfp_n_mic', 'enfp_sitting_wrapped_in_a', '그냥', 'girl_n_enfp_laugh'),
 ('duo', 'm5', '이상한 사람 등장', '내가 더 이상하게', 'girl_n_enfp_weird', None, 'enfp_n_silly_dance', '그 사람'),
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
