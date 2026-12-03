# 근거(research/istp_more_c.md is38): m1=①② ★★ m2=① ★(~대요) m3=⑦⑧⑨ ★★ m4=③ ★(~대요) m5=①④⑤ ★★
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
TITLE = ('군대에서', '잇팁')
ENDNOTE = None
LINES = [
 ('m1', '[playful] 입대하고 처음엔 동기들이랑 어색한데, 몇 달 지나면 제일 말이 많아져요.', '입대하고 처음엔 동기들이랑 어색한데,\n몇 달 지나면 제일 말이 많아져요.'),
 ('m2', '[deadpan] 자기 관물대는 좀 어질러져 있어도, 맡은 청소 구역은 반짝반짝하대요.', '자기 관물대는 좀 어질러져 있어도,\n맡은 청소 구역은 반짝반짝하대요.'),
 ('m3', '[impressed] 장비가 고장 나면 다들 잇팁부터 찾아요. 말없이 뚝딱 고쳐 놓거든요.', '장비가 고장 나면 다들 잇팁부터 찾아요.\n말없이 뚝딱 고쳐 놓거든요.'),
 ('m4', '[playful] 근무 설 때 후임이 옆에서 사십 분을 떠들어도, 배경음악 삼아 잘 듣는대요.', '근무 설 때 후임이 옆에서 40분을 떠들어도,\n배경음악 삼아 잘 듣는대요.'),
 ('m5', '[warm] 제대할 땐 "다신 안 가" 해 놓고, 군대 얘기는 누구보다 재밌게 해요.', '제대할 땐 "다신 안 가" 해 놓고,\n군대 얘기는 누구보다 재밌게 해요.'),
]
def pages(E):
    return {
     'm1': beat(E, '처음: 어색', '몇 달 뒤: 수다왕', 'istp_n_c_army_cap', 'istp_n_c_talk_excited', 0.5, rs=115),
     'm2': beat(E, '내 관물대: 대충', '청소 구역: 반짝', 'istp_sitting_on_the_floor', 'istp_n_c_mop', 0.45, ts=110, rs=115),
     'm3': beat(E, '장비 고장', '말없이 뚝딱', 'istp_head_and_small_shoulders', 'istp_sitting_and_fixing_a', 0.5),
     'm4': beat(E, '후임 수다 40분', '= 배경음악', 'istp_standing_centered_hands_in', 'istp_sitting_cross_legged_calmly', 0.5),
     'm5': beat(E, '"다신 안 가"', '군대 썰은 꿀잼', 'istp_waving_one_hand_dismissively', 'istp_jumping_excitedly_with_both', 0.45),
    }
