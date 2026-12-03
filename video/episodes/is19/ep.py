# 근거: k1=is19-1★★★(고백 잘 안 함, 해 본 적 없음) k2=is19-2★★★(확신 설 때만, 둘이 있을 때 짧게) k3=is19-3★("먼저 고백하는 게 어때서" 흘림=신호→"~래요") k4=is19-4★★(담백하게, 사람 많은 데선 도망) k5=is19-5★★(포커페이스인데 얼굴 새빨개짐)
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
TITLE = ('잇팁이 고백할 때', '고백 받을 때')
ENDNOTE = None
LINES = [
 ('k1', '[playful] 잇팁은 고백을 잘 안 해요. 고백해 본 적 없다는 잇팁도 수두룩해요.', '잇팁은 고백을 잘 안 해요.\n고백해 본 적 없다는 잇팁도 수두룩해요.'),
 ('k2', '[calm] 상대 마음이 조금이라도 헷갈리면 안 하고, 확신이 설 때만 해요. 둘만 있을 때, 아주 짧게요.', '상대 마음이 조금이라도 헷갈리면 안 하고, 확신이\n설 때만 해요. 둘만 있을 때, 아주 짧게요.'),
 ('k3', '[playful] 그 대신 이런 말을 흘려요. "먼저 고백하는 게 뭐 어때서?" 이건 고백해 달라는 신호래요.', '그 대신 이런 말을 흘려요. "먼저 고백하는 게\n뭐 어때서?" 이건 고백해 달라는 신호래요.'),
 ('k4', '[warm] 잇팁한테 고백할 땐 담백하게요. 사람 많은 데서 하면, 창피해서 도망갈 수도 있어요.', '잇팁한테 고백할 땐 담백하게요. 사람 많은 데서\n하면, 창피해서 도망갈 수도 있어요.'),
 ('k5', '[surprised] 고백을 받으면요, 표정은 그대로인데 얼굴이 새빨개져요. 리액션은 고장 나고요.', '고백을 받으면요, 표정은 그대로인데\n얼굴이 새빨개져요. 리액션은 고장 나고요.'),
]
def pages(E):
    return {
     'k1': beat(E, '고백해 본 적?', '없다는 잇팁 수두룩', 'istp_standing_clueless_blank_expression', 'istp_centered_shrugging_with_both', 0.4, rs=110),
     'k2': beat(E, '헷갈리면 X', '확신 서면 짧게', 'istp_crossing_both_arms_in', 'istp_n_a_confess', 0.5),
     'k3': beat(E, '"먼저 고백하는 게', '어때서?" = 신호', 'istp_looking_away_and_whistling', 'girl_centered_had_a_bright', 0.6, ts=105, rs=115),
     'k4': beat(E, '고백은 담백하게', '사람 많은 데 X', 'girl_proudly_holding_up_a', 'istp_n_a_run', 0.45),
     'k5': beat(E, '고백 받으면', '표정 그대로, 얼굴 빨강', 'istp_facing_front_deadpan_two', 'istp_n_a_red_face', 0.4, rs=110),
    }
