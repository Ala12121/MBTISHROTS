# 근거(research/istp_more_b.md is27): e1=1·2 ★★ e2=3·4 ★★ e3=5·6·7·8 ★★★ e4=9·10·11 ★★★('딴 걸 하고 싶다'는 9의 말 → ~대요) e5=12·13·5 ★★★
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
TITLE = ('잇팁이 밥 먹을 때', '보이는 특징')
ENDNOTE = None
LINES = [
 ('e1', '[calm] 메뉴는 금방 골라요. 메뉴판을 처음부터 끝까지 읽는 일은 없어요.', '메뉴는 금방 골라요. 메뉴판을\n처음부터 끝까지 읽는 일은 없어요.'),
 ('e2', '[playful] 음식이 나오면 사진 없이 바로 먹어요. 찍어도 딱 한 장이에요.', '음식이 나오면 사진 없이 바로 먹어요.\n찍어도 딱 한 장이에요.'),
 ('e3', '[deadpan] 웨이팅이 한 시간이라고요? "그냥 옆집 가자."', '웨이팅이 한 시간이라고요?\n"그냥 옆집 가자."'),
 ('e4', '[calm] 혼자 먹을 땐 요리보다 배달이에요. 설거지할 시간에 딴 걸 하고 싶대요.', '혼자 먹을 땐 요리보다 배달이에요.\n설거지할 시간에 딴 걸 하고 싶대요.'),
 ('e5', '[surprised] 근데 좋아하는 음식 앞에서는 눈빛이 달라져요. 그건 절대 양보 안 해요.', '근데 좋아하는 음식 앞에서는 눈빛이 달라져요.\n그건 절대 양보 안 해요.'),
]
def pages(E):
    return {
     'e1': beat(E, '메뉴 고르기', '3초', 'istp_still_deadpan_flat_eyes', 'istp_n_b_menu', 0.45, rs=150),
     'e2': beat(E, '음식 사진?', '바로 먹음', 'girl_looking_at_her_phone', 'istp_n_b_eat_now', 0.4),
     'e3': beat(E, '웨이팅 1시간', '"옆집 가자"', 'istp_standing_flat_dash_eyes', 'istp_seen_from_the_side', 0.5),
     'e4': beat(E, '혼밥은', '배달', 'istp_n_dishes', 'istp_n_b_delivery', 0.4, rs=150),
     'e5': beat(E, '좋아하는 음식 앞', '양보 없음', 'istp_still_deadpan_flat_eyes', 'istp_n_b_meat_guard', 0.45, ts=110),
    }
