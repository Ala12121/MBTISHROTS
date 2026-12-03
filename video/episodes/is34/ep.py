# 근거(research/istp_more_c.md is34): v1=①②③④⑬ ★★★ v2=⑦ ★(~대요) v3=⑦ ★(~대요) v4=⑧⑨⑩ ★★ v5=⑪⑫⑦⑩ ★★★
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
TITLE = ('처음 보는 사람 앞', '잇팁')
ENDNOTE = None
LINES = [
 ('v1', '[playful] 처음 만난 사람들은 잇팁을 좀 어려워해요. 말도 없고, 깐깐해 보여서요.', '처음 만난 사람들은 잇팁을 좀 어려워해요.\n말도 없고, 깐깐해 보여서요.'),
 ('v2', '[warm] 근데 사실 속으론, 덜 차가워 보이는 대답을 고르느라 바쁘대요.', '근데 사실 속으론,\n덜 차가워 보이는 대답을 고르느라 바쁘대요.'),
 ('v3', '[deadpan] 그러다 타이밍을 놓쳐서, 본의 아니게 대답을 씹은 사람이 된대요.', '그러다 타이밍을 놓쳐서,\n본의 아니게 대답을 씹은 사람이 된대요.'),
 ('v4', '[surprised] 대신 좋아하는 분야 얘기가 나오면, 갑자기 말이 많아져요.', '대신 좋아하는 분야 얘기가 나오면,\n갑자기 말이 많아져요.'),
 ('v5', '[playful] 첫인상은 제일 어려운 사람인데, 친해지고 나면 제일 웃긴 사람이에요.', '첫인상은 제일 어려운 사람인데,\n친해지고 나면 제일 웃긴 사람이에요.'),
]
def pages(E):
    return {
     'v1': beat(E, '첫인상', '어려운 사람', 'istp_facing_front_deadpan_two', 'girl_n_istp_c_nervous', 0.45),
     'v2': beat(E, '겉: 무심', '속: 대답 고르는 중', 'istp_standing_flat_dash_eyes', 'istp_n_c_nervous_think', 0.4, rs=110),
     'v3': beat(E, '고르다 보니…', '대답 타이밍 놓침', 'istp_standing_clueless_blank_expression', 'istp_struck_by_a_cartoon', 0.45, rs=115),
     'v4': beat(E, '관심 분야 등장', '말 많아짐', 'istp_sitting_cross_legged_calmly', 'istp_n_c_talk_excited', 0.45),
     'v5': beat(E, '첫인상: 어려움', '친해지면: 웃김', 'istp_crossing_both_arms_in', 'istp_n_silly', 0.5, ts=110),
    }
