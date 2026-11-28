# ENFP 새 편 ep04 — 근거(ENFP 조사 노트 번호, ★ 확산도)
#  o1: P39 시끄럽기만? 진지할 땐 진지 ★★★
#  o2: 1212 발라드 좋아함? 과몰입해서 슬픈 노래 피함 ★★★
#  o3: P32·804 "귀엽다"=호감? 그냥 감탄사 ★★★
#  o4: 217 TMI=다 털어놓음? 속 얘기는 안 함 ★★★
#  o5: P29 착하기만? 선 넘으면 마지막 하나에 끝 ★★★
TITLE = ('엔프피에 대한 오해', '진짜는 이래요')
ENDNOTE = None
VOICE = dict(stability=0.55, style=0.35)
LINES = [
 ('o1', '[calm] 엔프피는 시끄럽기만 하다고요? 진지할 땐 누구보다 진지해요.', '엔프피는 시끄럽기만 하다고요?\n진지할 땐 누구보다 진지해요.'),
 ('o2', '[warm] 감성 풍부하니까 발라드 좋아하죠? 한번 빠지면 펑펑 울어서, 슬픈 노래는 일부러 피해요.', '감성 풍부하니까 발라드 좋아하죠?\n펑펑 울어서, 슬픈 노래는 일부러 피해요.'),
 ('o3', '[playful] 귀엽다고 하면 날 좋아하나 싶죠? 엔프피한텐 그냥 감탄사예요.', '"귀엽다" 하면 날 좋아하나 싶죠?\n엔프피한텐 그냥 감탄사예요.'),
 ('o4', '[calm] 티엠아이가 많으니까 다 털어놓는 것 같죠? 진짜 속 얘기는 꺼내지도 않아요.', 'TMI가 많으니까 다 털어놓는 것 같죠?\n진짜 속 얘기는 꺼내지도 않아요.'),
 ('o5', '[calm] 착하기만 하다고요? 여러 번 참아 주다가, 선 넘는 마지막 하나에 끝이에요.', '착하기만 하다고요? 여러 번 참아 주다가,\n선 넘는 마지막 하나에 끝이에요.'),
]
PAGES = [
 ('myth', 'o1', '시끄럽기만', '진지할 땐 진지', 'enfp_talking_excitedly_with_many', 'enfp_sitting_with_chin_resting', '진지할'),
 ('myth', 'o2', '발라드 좋아함', '슬픈 노래 피함', 'enfp_dreamy_eyes_looking_up', 'enfp_n_sob_headphones', '한번'),
 ('myth', 'o3', '"귀엽다" = 호감', '그냥 감탄사', 'girl_centered_hands_clasped_near', 'enfp_n_cute_cat', '엔프피한텐'),
 ('myth', 'o4', '다 털어놓음', '속 얘기는 안 함', 'enfp_holding_a_phone_with', 'enfp_n_secret', '진짜'),
 ('myth', 'o5', '착하기만', '선 넘으면 끝', 'enfp_big_carefree_happy_smile', 'enfp_n_line_stop', '선 넘는'),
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
