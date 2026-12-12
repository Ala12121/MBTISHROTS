# 근거(research/entp_more_c.md en38): g1=1·2·3·5 ★★★ g2=6·3 ★★ g3=6·7 ★★ g4=8 ★(~대요) g5=7·6 ★★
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
TITLE = ('군대에서', '엔팁')
ENDNOTE = None
LINES = [
 ('g1', '[playful] 훈련소 첫 주부터, 엔팁 머릿속엔 이 생각뿐이에요. "이거, 이렇게 하면 더 빠를 텐데."', '훈련소 첫 주부터 엔팁 머릿속엔 이 생각뿐.\n"이거, 이렇게 하면 더 빠를 텐데."'),
 ('g2', '[playful] "왜요?"는 못 하니까, 끝에 "말입니다"를 붙여서 물어봐요.', '"왜요?"는 못 하니까,\n끝에 "말입니다"를 붙여서 물어봐요.'),
 ('g3', '[cheerful] 그래서 별명이 괴짜가 되기도 하는데, 이상하게 미움은 안 받아요.', '그래서 별명이 꼴통이 되기도 하는데,\n이상하게 미움은 안 받아요.'),
 ('g4', '[impressed] 사격이나 구호처럼 하나에 꽂히면, 의외의 에이스가 되기도 한대요.', '사격이나 구호처럼 하나에 꽂히면,\n의외의 에이스가 되기도 한대요.'),
 ('g5', '[warm] 그리고 제대할 때쯤, 동기들이 그래요. "너 덕분에 군 생활 웃겼다."', '그리고 제대할 때쯤, 동기들이 그래요.\n"너 덕분에 군 생활 웃겼다."'),
]
def pages(E):
    return {
     'g1': beat(E, '훈련소 1주 차', '"더 빠른 방법 있는데"', 'entp_n_c_army', 'entp_n_c_army_idea', 0.45, rs=105),
     'g2': beat(E, '"왜요?" 금지', '"…말입니다?"', 'entp_lips_pressed_tightly_shut', 'entp_n_c_army_idea', 0.45),
     'g3': beat(E, '별명: 괴짜', '미움: 0', 'entp_n_c_army', 'entp_n_c_army_laugh', 0.5),
     'g4': beat(E, '하나 꽂히면', '의외의 에이스', 'entp_n_c_army', 'entp_both_arms_raised_in', 0.5),
     'g5': beat(E, '전역 날', '"너 덕분에 웃겼다"', 'entp_n_c_army_laugh', 'entp_n_halo', 0.4, rs=110),
    }
