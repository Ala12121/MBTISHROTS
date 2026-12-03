# 근거(research/istp_more_b.md is22): b1=12·13·4 ★★ b2=2·3·4·5·6·1 ★★★ b3=7·8 ★★ b4=1·3·14·15 ★★★ b5=16·17·18·19 ★★★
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
TITLE = ('잇팁 취미 특', '꽂히면 이래요')
ENDNOTE = None
LINES = [
 ('b1', '[excited] 잇팁은 뭔가에 꽂히면 그날 바로 시작해요. "언젠가 해 봐야지"가 없어요.', '잇팁은 뭔가에 꽂히면 그날 바로 시작해요.\n"언젠가 해 봐야지"가 없어요.'),
 ('b2', '[playful] 그리고 시작은 늘 장비부터예요. 실력은 그다음 문제고요.', '그리고 시작은 늘 장비부터예요.\n실력은 그다음 문제고요.'),
 ('b3', '[calm] 설명서는 잘 안 봐요. 일단 만져 보고, 막히면 그때 찾아봐요.', '설명서는 잘 안 봐요.\n일단 만져 보고, 막히면 그때 찾아봐요.'),
 ('b4', '[surprised] 평소엔 말이 없는데, 그 취미 얘기만 나오면 갑자기 말이 많아져요.', '평소엔 말이 없는데, 그 취미 얘기만 나오면\n갑자기 말이 많아져요.'),
 ('b5', '[deadpan] 근데 정작 "취미가 뭐예요?" 하고 물어보면요, 할 말이 없어요.', '근데 정작 "취미가 뭐예요?" 하고 물어보면요,\n할 말이 없어요.'),
]
def pages(E):
    return {
     'b1': beat(E, '꽂히면', '그날 바로 시작', 'istp_a_light_bulb_turning', 'istp_jumping_excitedly_with_both', 0.45),
     'b2': beat(E, '시작은', '장비부터', 'istp_carrying_a_tall_stack', 'istp_n_b_gear_clumsy', 0.4),
     'b3': beat(E, '설명서?', '일단 만져 봄', 'istp_n_b_toss_manual', 'istp_rolling_up_his_sleeves', 0.4),
     'b4': beat(E, '평소엔 조용', '취미 얘기엔 수다쟁이', 'istp_still_deadpan_flat_eyes', 'istp_n_b_talk_hobby', 0.45, rs=110),
     'b5': beat(E, '"취미가 뭐예요?"', '할 말이 없음', 'girl_centered_cheerfully_pointing_up', 'istp_standing_flat_dash_eyes', 0.55),
    }
