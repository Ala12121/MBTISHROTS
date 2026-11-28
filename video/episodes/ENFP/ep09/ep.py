# ENFP 새 편 ep09 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  p1: 1203 즉흥 제안엔 "좋아, 가자!" ★★★
#  p2: 1203 아이보다 행사에 더 신남 ★★★
#  p3: 1221 50~60대 엔프피 부모, 전화하면 항상 밖 ★★★
#  p4: 1221·201 나이 먹어도 애처럼, 노래·춤이 일상 ★★★
#  p5: 201 안 하면 "어디 아파?" ★★★
TITLE = ('엔프피 부모', '특징')
ENDNOTE = None
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('p1', '[cheerful] 엔프피 부모한테 지금 바다 갈래? 하면요, 묻지도 않고 바로 좋아, 가자! 해요.', '엔프피 부모한테 "지금 바다 갈래?" 하면요,\n묻지도 않고 바로 "좋아, 가자!" 해요.'),
 ('p2', '[playful] 아이 소풍 날엔요, 아이보다 먼저 일어나서 들떠 있어요.', '아이 소풍 날엔요,\n아이보다 먼저 일어나서 들떠 있어요.'),
 ('p3', '[warm] 오육십 대가 돼도 똑같아요. 전화하면 항상 밖이에요.', '50~60대가 돼도 똑같아요.\n전화하면 항상 밖이에요.'),
 ('p4', '[cheerful] 나이를 먹어도 노는 건 그대로고요, 노래랑 춤은 그냥 일상이에요.', '나이를 먹어도 노는 건 그대로고요,\n노래랑 춤은 그냥 일상이에요.'),
 ('p5', '[playful] 그래서 하루 조용하면요, 가족들이 어디 아파? 해요.', '그래서 하루 조용하면요,\n가족들이 "어디 아파?" 해요.'),
]
PAGES = [
 ('duo', 'p1', '"지금 바다 갈래?"', '"좋아, 가자!"', 'girl_centered_cheerfully_pointing_up', 'enfp_centered', 'enfp_reaching_one_hand_forward', '묻지도'),
 ('duo', 'p2', '아이 소풍 날', '부모가 먼저 기상', 'girl_centered_lying_in_bed', None, 'enfp_waking_up_stretching_with', '아이보다'),
 ('duo', 'p3', '50~60대 엔프피', '전화하면 항상 밖', 'girl_holding_up_her_phone', None, 'enfp_n_hiking', '전화하면'),
 ('one', 'p4', '나이는 숫자', '노래·춤 = 일상', 'enfp_centered2', 'enfp_n_sing', '노래랑'),
 ('duo', 'p5', '하루 조용', '"어디 아파?"', 'enfp_sitting_with_chin_resting', None, 'girl_surrounded_by_scribbled_spiral', '가족들이'),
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
