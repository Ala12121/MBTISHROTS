# 근거: w1=812(빈말 안 함, "다음에 ~하자"는 진심) w2=812("다음에 기회 되면"은 거절) w3=I252·652("괜찮아"는 진짜 괜찮음) w4=I644(전화 "왜?"는 용건 궁금) w5=880(소용없으면 입 다묾)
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
TITLE = ('잇팁 말은', '그대로 믿으세요')
ENDNOTE = None
LINES = [
 ('w1', '[calm] 잇팁이 "다음에 밥 먹자" 했다면요, 진짜 먹자는 거예요. 빈말을 안 하거든요.', '잇팁이 "다음에 밥 먹자" 했다면요,\n진짜 먹자는 거예요. 빈말을 안 하거든요.'),
 ('w2', '[playful] 대신 "다음에 기회 되면"은요, 정중한 거절이에요.', '대신 "다음에 기회 되면"은요,\n정중한 거절이에요.'),
 ('w3', '[warm] "괜찮아"도 돌려 말하는 게 아니에요. 진짜 괜찮은 거예요.', '"괜찮아"도 돌려 말하는 게 아니에요.\n진짜 괜찮은 거예요.'),
 ('w4', '[playful] 전화 받자마자 "왜?" 하는 것도, 화난 게 아니라 용건이 진짜 궁금한 거고요.', '전화 받자마자 "왜?" 하는 것도, 화난 게 아니라\n용건이 진짜 궁금한 거고요.'),
 ('w5', '[serious] 진짜 신경 쓸 건, 잇팁이 입을 닫았을 때예요. 말해 봐야 소용없다는 뜻이거든요.', '진짜 신경 쓸 건, 잇팁이 입을 닫았을 때예요.\n말해 봐야 소용없다는 뜻이거든요.'),
]
def pages(E):
    return {
     'w1': beat(E, '"다음에 밥 먹자"', '진짜 먹자는 뜻', 'istp_standing_centered_hands_in', 'istp_centered_giving_a_calm', 0.4, ts=110),
     'w2': beat(E, '"기회 되면~"', '= 정중한 거절', 'istp_looking_away_and_whistling', 'istp_crossing_both_arms_in', 0.5),
     'w3': beat(E, '"괜찮아"', '진짜 괜찮음', 'girl_head_tilted_to_the', 'istp_leaning_back_relaxed_with', 0.5),
     'w4': beat(E, '"왜?"', '용건이 궁금할 뿐', 'istp_holding_a_phone_to', 'istp_centered_shrugging_with_both', 0.45),
     'w5': beat(E, '침묵', '말해 봐야 소용없음', 'istp_standing_staring_blankly_into', 'istp_waving_one_hand_dismissively', 0.5, rs=110),
    }
