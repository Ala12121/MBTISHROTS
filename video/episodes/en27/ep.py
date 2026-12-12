# 근거(research/entp_more_b.md en27): f1=1·2·3 ★★ f2=4·5 ★★ f3=7 ★(~대요) f4=8 ★(~대요) f5=9·10 ★★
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
def myth(E, wrong, right, p1, p2, cut, ws=115, rs=125):
    return [E.text_el('[오해]', 540, 545, 75, 0.0, 0.01, G), E.text_el(wrong, 540, 645, ws, 0.0, 0.01, G),
            E.img_el(p1, 540, 1230, E.B, 0.0, until=cut),
            E.text_el('[진짜]', 540, 775, 75, cut, cut + 0.01, E.RED), E.text_el(right, 540, 880, rs, cut, cut + 0.01, E.RED),
            E.img_el(p2, 540, 1230, E.B, cut)]
TITLE = ('엔팁 먹을 때 특', '맛있으면 화냄')
ENDNOTE = None
LINES = [
 ('f1', '[playful] 엔팁은 한 음식에 꽂히면, 질릴 때까지 그것만 먹어요.', '엔팁은 한 음식에 꽂히면,\n질릴 때까지 그것만 먹어요.'),
 ('f2', '[surprised] 그러다 처음 보는 메뉴가 있으면? 일단 시켜 봐요.', '그러다 처음 보는 메뉴가 있으면?\n일단 시켜 봐요.'),
 ('f3', '[deadpan] 진짜 맛있는 걸 먹으면, 너무 맛있어서 화가 난대요.', '진짜 맛있는 걸 먹으면,\n너무 맛있어서 화가 난대요.'),
 ('f4', '[calm] 속으로 별점을 매기는 엔팁도 있대요. 아직 만점 준 가게는 없대요.', '속으로 별점을 매기는 엔팁도 있대요.\n아직 만점 준 가게는 없대요.'),
 ('f5', '[warm] 그래도 친구가 배고프다고 하면, 갖고 있던 간식부터 다 꺼내 줘요.', '그래도 친구가 배고프다고 하면,\n갖고 있던 간식부터 다 꺼내 줘요.'),
]
def pages(E):
    return {
     'f1': beat(E, '꽂힌 음식', '질릴 때까지', 'entp_sitting_cross_legged_eating', 'entp_n_b_same_food', 0.45),
     'f2': beat(E, '처음 보는 메뉴', '일단 시킴', 'entp_leaning_forward_with_big', 'entp_n_b_order', 0.5),
     'f3': beat(E, '너무 맛있으면', '화남', 'entp_sitting_cross_legged_eating', 'entp_n_b_angry_yum', 0.55, rs=160),
     'f4': beat(E, '속으로', '별점 매기는 중', 'entp_unimpressed_flat_face_half', 'entp_smug_know_it_all', 0.45),
     'f5': beat(E, '"배고파…"', '간식 다 꺼냄', 'girl_centered_whining_and_pleading', 'entp_n_b_share_snack', 0.45),
    }
