# ENFP 새 편 ep06 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  d1: P3 새 취미는 장비부터 ★★★
#  d2: P3 시작 10개 끝 1개 ★★★
#  d3: P4 꽂힌 건 무섭게 팜 ★★
#  d4: 1001·235 단골 사장님들과 다 인사해서 점심 메뉴 못 고름 ★★★
#  d5: P5 감정이 얼굴에 다 써 있어 포커페이스가 제일 어려움 ★★★
TITLE = ('엔프피', '일상 특')
ENDNOTE = None
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('d1', '[playful] 새 취미가 생기면요, 일단 장비부터 풀세트로 사요.', '새 취미가 생기면요,\n일단 장비부터 풀세트로 사요.'),
 ('d2', '[calm] 그래서 시작한 건 열 개, 끝까지 간 건 한 개예요.', '그래서 시작한 건 10개,\n끝까지 간 건 1개예요.'),
 ('d3', '[cheerful] 대신 그 하나에 꽂히면요, 진짜 무섭게 파고들어요.', '대신 그 하나에 꽂히면요,\n진짜 무섭게 파고들어요.'),
 ('d4', '[playful] 단골집 사장님들이랑 다 인사하는 사이라서요, 점심 메뉴를 마음대로 못 골라요.', '단골집 사장님들이랑 다 인사하는 사이라서요,\n점심 메뉴를 마음대로 못 골라요.'),
 ('d5', '[playful] 그리고 제일 어려운 건요, 포커페이스예요. 얼굴에 다 써 있거든요.', '그리고 제일 어려운 건요, 포커페이스예요.\n얼굴에 다 써 있거든요.'),
]
PAGES = [
 ('one', 'd1', '새 취미 발견', '장비부터 풀세트', 'enfp_dreamy_eyes_looking_up', 'enfp_n_gear', '일단'),
 ('one', 'd2', '시작 10개', '끝 1개', 'enfp_n_gear', 'enfp_holding_up_a_sheet', '끝까지'),
 ('one', 'd3', '꽂힌 그 하나', '끝까지 판다', 'enfp_sitting_with_chin_resting', 'enfp_n_dig', '진짜'),
 ('one', 'd4', '단골집 사장님들', '메뉴 선택 불가', 'enfp_centered', 'enfp_n_lunch', '점심'),
 ('one', 'd5', '포커페이스', '얼굴에 다 써 있음', 'enfp_frozen_stiff_like_a', 'enfp_n_poker', '얼굴에'),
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
