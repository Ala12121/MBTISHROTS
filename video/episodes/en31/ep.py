# 근거(research/entp_more_c.md en31): f1=1·2·3·4 ★★★ f2=3·5·6·7 ★★★ f3=8·9·10·11 ★★★ f4=12·13 ★★ f5=14 ★(~래요)
G = (110, 110, 120)
def beat(E, top, red, p1, p2, cut, ts=120, rs=125, two1=None, two2=None):
    """앞 회색 글씨+포즈1 → cut에서 빨간 글씨+포즈2. top/red는 문자열 또는 줄 목록."""
    els = []
    tops = top if isinstance(top, list) else [top]
    reds = red if isinstance(red, list) else [red]
    y = 600 - (len(tops) - 1) * ts * 0.55
    for t in tops:
        els.append(E.text_el(t, 540, y, ts, 0.0, 0.01, G)); y += ts * 1.1
    y = max(y + 60, 820 - (len(reds) - 1) * rs * 0.3)
    for t in reds:
        els.append(E.text_el(t, 540, y, rs, cut, cut + 0.01, E.RED)); y += rs * 1.05
    if two1:   # 두 명: (왼쪽 포즈, 오른쪽 포즈)
        els.append(E.img_el(two1[0], 300, 1220, E.S, 0.0, until=cut if two2 else None))
        els.append(E.img_el(two1[1], 790, 1220, E.S, 0.0, until=cut if two2 else None))
    else:
        els.append(E.img_el(p1, 540, 1230, E.B, 0.0, until=cut))
    if two2:
        els.append(E.img_el(two2[0], 300, 1220, E.S, cut))
        els.append(E.img_el(two2[1], 790, 1220, E.S, cut))
    elif p2:
        els.append(E.img_el(p2, 540, 1230, E.B, cut))
    return els
TITLE = ('엔팁의', '친구 관계 특')
ENDNOTE = None
LINES = [
 ('f1', '[playful] 엔팁은 친해질수록 더 놀려요. 놀림을 받고 있다면, 이미 선택된 거예요.', '엔팁은 친해질수록 더 놀려요.\n놀림을 받고 있다면, 이미 선택된 거예요.'),
 ('f2', '[playful] "무인도에 하나만 가져간다면?" 같은 쓸데없는 얘기로, 두 시간은 기본이고요.', '"무인도에 하나만 가져간다면?" 같은\n쓸데없는 얘기로, 두 시간은 기본이고요.'),
 ('f3', '[calm] 아는 사람은 많아도, 속얘기까지 하는 친구는 손에 꼽아요.', '아는 사람은 많아도,\n속얘기까지 하는 친구는 손에 꼽아요.'),
 ('f4', '[warm] 그 친구들 앞에선 달라져요. 반박 대신 고개를 끄덕이는, 경청왕이 되거든요.', '그 친구들 앞에선 달라져요. 반박 대신\n고개를 끄덕이는, 경청왕이 되거든요.'),
 ('f5', '[warm] 그래서 약속에 못 간다고 하면, 진심으로 시무룩해진대요. "너 없으면 무슨 재미야."', '약속에 못 간다고 하면, 진심으로 시무룩.\n"너 없으면 무슨 재미야."'),
]
def pages(E):
    return {
     'f1': beat(E, '친해질수록', '더 놀림 = 찜', None, 'entp_holding_the_belly_and', 0.5, two1=('entp_n_a_tease', 'girl_centered_sulking_with_puffed'), two2=('entp_n_a_tease', 'girl_n_enfp_laugh')),
     'f2': beat(E, '쓸데없는 토론', '2시간 기본', 'entp_n_debate', 'entp_n_trivia', 0.55),
     'f3': beat(E, '아는 사람: 많음', '찐친: 손에 꼽음', 'entp_innocent_bright_clueless_smile', 'entp_n_c_fingers', 0.5, ts=110, rs=115),
     'f4': beat(E, '반박왕', '이젠 경청왕', 'entp_arms_crossed_tightly_stubborn', 'entp_n_c_listen', 0.4),
     'f5': beat(E, '"나 못 가…"', '엔팁: 시무룩', 'girl_bowing_slightly_with_an', 'entp_n_c_sulk', 0.5),
    }
