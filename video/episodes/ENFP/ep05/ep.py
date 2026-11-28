# ENFP 새 편 ep05 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  w1: 434 회사에선 딴사람(조용) ★★★
#  w2: 435 그래도 노래·흥이 새어 나옴 ★★★
#  w3: 441 칭찬하면 일함 ★★★
#  w4: 1210 혼자 일엔 시들고 동료 있으면 버팀 ★★★
#  w5: 442 하루 여러 번 그만두고 싶지만 다님 ★★★
TITLE = ('엔프피', '회사에서 특')
ENDNOTE = '(내일도 콧노래 부르며 출근)'
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('w1', '[calm] 회사에서 엔프피는요, 생각보다 조용해요. 밖에서랑 거의 딴사람이에요.', '회사에서 엔프피는요, 생각보다 조용해요.\n밖에서랑 거의 딴사람이에요.'),
 ('w2', '[playful] 근데 일에 집중하다 보면요, 콧노래가 저절로 새어 나와요.', '근데 일에 집중하다 보면요,\n콧노래가 저절로 새어 나와요.'),
 ('w3', '[cheerful] 그리고 칭찬 한마디 들으면요, 일하는 속도가 두 배가 돼요.', '그리고 칭찬 한마디 들으면요,\n일하는 속도가 두 배가 돼요.'),
 ('w4', '[warm] 혼자 하는 일엔 금방 시드는데요, 옆에 동료만 있어도 버텨요.', '혼자 하는 일엔 금방 시드는데요,\n옆에 동료만 있어도 버텨요.'),
 ('w5', '[playful] 하루에도 몇 번씩 그만두고 싶은데요, 그래도 다녀요. 내일도요.', '하루에도 몇 번씩 그만두고 싶은데요,\n그래도 다녀요. 내일도요.'),
]
PAGES = [
 ('one', 'w1', '회사에선 조용', '거의 딴사람', 'enfp_n_desk_quiet', 'enfp_frozen_stiff_like_a', '밖에서랑'),
 ('one', 'w2', '조용히 집중', '콧노래 새어 나옴', 'enfp_n_desk_quiet', 'enfp_n_desk_humming', '콧노래'),
 ('duo', 'w3', '칭찬 한마디', '속도 2배', 'girl_n_enfp_thumbsup', 'enfp_n_desk_quiet', 'enfp_jumping_high_with_both', '일하는'),
 ('duo3', 'w4', '혼자 하는 일', '동료 있으면 버팀', 'enfp_n_wilted', 'girl_sitting_and_working_confidently', 'enfp_n_desk_humming', '옆에'),
 ('one', 'w5', '하루 퇴사 생각 5번', '그래도 출근', 'enfp_n_resign', 'enfp_n_commute', '그래도'),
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
