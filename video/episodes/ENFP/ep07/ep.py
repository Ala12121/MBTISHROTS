# ENFP 새 편 ep07 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  r1: 1010 애정을 말로 주고받고 싶음("사랑해" 장문) ★★★
#  r2: 1220 좋아할수록 답장이 늦을 수도, 잘 쓰려다 ★★(→ ~래요)
#  r3: 806 밀당은 싫은데 부담 줄까 봐 상대 속도에 맞춤 ★★★
#  r4: P17 같이 있는 시간이 곧 사랑 ★★
#  r5: P17 옆에 있으면 충전 ★★
TITLE = ('연애 중인 엔프피', '특징')
ENDNOTE = None
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('r1', '[warm] 연애 중인 엔프피는요, 사랑한다는 말을 자주 주고받고 싶어요. 그것도 장문으로요.', '연애 중인 엔프피는요, 사랑한다는 말을\n자주 주고받고 싶어요. 그것도 장문으로요.'),
 ('r2', '[calm] 근데 좋아하는 사람일수록 답장이 늦을 수도 있대요. 잘 쓰고 싶어서 고치다가요.', '근데 좋아하는 사람일수록 답장이 늦을 수도 있대요.\n잘 쓰고 싶어서 고치다가요.'),
 ('r3', '[warm] 밀당은 싫은데요, 상대가 부담스러울까 봐 속도는 맞춰 줘요.', '밀당은 싫은데요,\n상대가 부담스러울까 봐 속도는 맞춰 줘요.'),
 ('r4', '[cheerful] 그리고 엔프피한텐요, 같이 있는 시간이 곧 사랑이에요.', '그리고 엔프피한텐요,\n같이 있는 시간이 곧 사랑이에요.'),
 ('r5', '[playful] 아무것도 안 해도 돼요. 옆에만 있으면 백 퍼센트 충전돼요.', '아무것도 안 해도 돼요.\n옆에만 있으면 100% 충전돼요.'),
]
PAGES = [
 ('one', 'r1', '"사랑해"', '장문으로', 'enfp_throwing_hearts_and_stars', 'enfp_gripping_a_phone_with', '그것도'),
 ('one', 'r2', '답장이 늦다?', '잘 쓰려다 미룸', 'girl_head_tilted_to_the', 'enfp_n_drafts', '잘 쓰고'),
 ('duo3', 'r3', '밀당은 싫음', '속도는 맞춤', 'enfp_running_forward_fast_holding', 'enfp_n_slow', 'girl_centered_hands_clasped_near', '속도는'),
 ('duo3', 'r4', '엔프피의 사랑', '= 같이 있는 시간', 'enfp_dreamy_eyes_looking_up', 'enfp_waking_up_stretching_with', 'girl_sitting_relaxed_reading_a', '같이'),
 ('one', 'r5', '아무것도 안 함', '그래도 충전 100%', 'enfp_lying_face_down_flat', 'enfp_n_full_battery', '옆에만'),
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
