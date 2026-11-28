# ENFP 새 편 ep03 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  j1: 212 제일 아픈 말 "너 재미없어" ★★★
#  j2: 211 제일 서운한 건 나 빼고 노는 것 ★★★
#  j3: 219 손절 감옥에 넣음 ★★★
#  j4: 219 먹을 거 하나에 석방 ★★★
#  j5: 219 그리고 또 넣음 ★★★
TITLE = ('엔프피', '손절 감옥')
ENDNOTE = '(출소 기념 떡볶이는 또 받음)'
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('j1', '[calm] 엔프피가 제일 아파하는 말이요? 욕이 아니에요. 너 재미없어, 예요.', '엔프피가 제일 아파하는 말이요?\n욕이 아니에요. "너 재미없어"예요.'),
 ('j2', '[warm] 제일 서운한 건요, 나만 빼고 자기들끼리 논 거예요.', '제일 서운한 건요,\n나만 빼고 자기들끼리 논 거예요.'),
 ('j3', '[playful] 그럼 바로 손절 감옥에 넣어요. 면회도 안 돼요.', '그럼 바로 손절 감옥에 넣어요.\n면회도 안 돼요.'),
 ('j4', '[cheerful] 근데 떡볶이 하나 사 오면요, 바로 석방이에요.', '근데 떡볶이 하나 사 오면요,\n바로 석방이에요.'),
 ('j5', '[playful] 그리고 다음 날이면요, 별일 아닌 걸로 또 넣어요.', '그리고 다음 날이면요,\n별일 아닌 걸로 또 넣어요.'),
]
PAGES = [
 ('duo', 'j1', '제일 아픈 말', '"너 재미없어"', 'girl_calmly_saying_a_one', 'enfp_centered', 'enfp_n_heartbroken', '너 재미'),
 ('one', 'j2', '제일 서운한 것', '나 빼고 논 거', 'enfp_looking_at_a_phone', 'enfp_n_sad_phone', '나만'),
 ('duo', 'j3', '손절 감옥 입소', '면회 금지', 'girl_n_enfp_jail', 'enfp_n_jail_key', 'enfp_pouting_angrily_with_puffed', '면회'),
 ('duo', 'j4', '떡볶이 1컵', '즉시 석방', 'girl_n_enfp_snack', 'enfp_pouting_angrily_with_puffed', 'enfp_n_eat_happy', '바로'),
 ('duo2', 'j5', '다음 날', '또 수감', 'girl_waving_cheerfully_with_headphones', 'enfp_big_carefree_happy_smile', 'girl_n_enfp_jail', 'enfp_n_jail_key', '별일'),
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
