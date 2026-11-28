# ENFP 새 편 ep08 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  c1: 630 외향인데 혼자 시간 필요 ★★★
#  c2: 630 활짝 열린 책인데 속은 미스터리 ★★★
#  c3: 1008 "너 엔프피 아니지?" 오래 본 사람만 앎 ★★★
#  c4: 1213 제일 못 견디는 건 귀여운 척 연기하는 엔프피 ★★★
#  c5: 446 꽃밭인 척도 함, 다 보고 있음 ★★★(자학 톤)
TITLE = ('엔프피는', '모순 덩어리')
ENDNOTE = '(꽃밭도 진짜, 다 보는 것도 진짜)'
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('c1', '[playful] 엔프피는요, 외향인인데 혼자 있는 시간이 꼭 필요해요.', '엔프피는요, 외향인인데\n혼자 있는 시간이 꼭 필요해요.'),
 ('c2', '[calm] 활짝 열린 책 같은데요, 속은 의외로 미스터리예요.', '활짝 열린 책 같은데요,\n속은 의외로 미스터리예요.'),
 ('c3', '[playful] 처음 본 사람은 너 엔프피 아니지? 해요. 오래 본 사람만 알아요.', '처음 본 사람은 "너 엔프피 아니지?" 해요.\n오래 본 사람만 알아요.'),
 ('c4', '[calm] 엔프피가 제일 못 견디는 거요? 귀여운 척 연기하는 엔프피예요.', '엔프피가 제일 못 견디는 거요?\n귀여운 척 연기하는 엔프피예요.'),
 ('c5', '[playful] 그리고 머릿속 꽃밭인 척도 해요. 근데 사실 다 보고 있어요.', '그리고 머릿속 꽃밭인 척도 해요.\n근데 사실 다 보고 있어요.'),
]
PAGES = [
 ('one', 'c1', '외향인', '혼자 시간 필수', 'enfp_centered2', 'enfp_n_alone_tea', '혼자'),
 ('one', 'c2', '활짝 열린 책', '속은 미스터리', 'enfp_talking_excitedly_with_many', 'enfp_n_mystery', '속은'),
 ('duo', 'c3', '"너 엔프피 아니지?"', '오래 봐야 앎', 'girl_head_tilted_to_the', 'enfp_frozen_stiff_like_a', 'enfp_jumping_high_with_both', '오래'),
 ('duo3', 'c4', '제일 못 견디는 것', '귀여운 척 엔프피', 'enfp_sitting_with_chin_resting', 'enfp_n_fake_cute', 'enfp_n_cringe', '귀여운'),
 ('one', 'c5', '머릿속 꽃밭', '사실 다 봄', 'enfp_big_carefree_happy_smile', 'enfp_n_side_eye', '근데'),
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
