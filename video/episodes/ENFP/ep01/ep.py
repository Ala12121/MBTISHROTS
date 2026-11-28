# ENFP 새 편 ep01 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  e1: 1201 생일은 생일 주간 ★★★
#  e2: 1201 친구 결혼식 축하 춤 2주 연습 ★★★
#  e3: P21·459 비싼 선물보다 손편지에 감동 ★★★
#  e4: 1120 귀여운 사진 친구에게 제일 먼저 ★★★
#  e5: 1203 아이보다 행사에 더 신난 엔프피 부모 ★★★
TITLE = ('엔프피는', '이벤트에 진심이에요')
ENDNOTE = '(끝나자마자 다음 행사 찾는 중)'
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('e1', '[cheerful] 엔프피한테 생일은 하루가 아니에요. 일주일 내내 생일 주간이에요.', '엔프피한테 생일은 하루가 아니에요.\n일주일 내내 생일 주간이에요.'),
 ('e2', '[playful] 친구 결혼식 축하 춤이요? 이 주 동안 연습해요. 신랑 신부보다 더 떨려요.', '친구 결혼식 축하 춤이요? 2주 동안 연습해요.\n신랑 신부보다 더 떨려요.'),
 ('e3', '[warm] 근데 비싼 선물보다요, 손편지 한 장에 훨씬 크게 감동해요.', '근데 비싼 선물보다요,\n손편지 한 장에 훨씬 크게 감동해요.'),
 ('e4', '[cheerful] 길에서 귀여운 걸 보면요, 사진 찍어서 친구한테 제일 먼저 보내요.', '길에서 귀여운 걸 보면요,\n사진 찍어서 친구한테 제일 먼저 보내요.'),
 ('e5', '[playful] 그리고 엔프피가 부모가 되면요, 아이 운동회에서 아이보다 더 신나요.', '그리고 엔프피가 부모가 되면요,\n아이 운동회에서 아이보다 더 신나요.'),
]
PAGES = [
 ('one', 'e1', '생일 = 하루?', '생일 주간!', 'enfp_centered', 'enfp_n_party_hat', '일주일'),
 ('one', 'e2', '축하 춤 2주 연습', '신랑보다 더 떨림', 'enfp_n_dance', 'enfp_frozen_stiff_like_a', '신랑'),
 ('one', 'e3', '비싼 선물', '손편지 한 장', 'girl_proudly_holding_up_a', 'enfp_n_letter_tears', '손편지'),
 ('one', 'e4', '귀여운 거 발견', '친구한테 바로 전송', 'enfp_n_photo_puppy', 'enfp_holding_a_phone_with', '사진'),
 ('one', 'e5', '아이 운동회', '부모가 더 신남', 'enfp_reaching_one_hand_forward', 'enfp_n_cheer', '아이보다'),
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
