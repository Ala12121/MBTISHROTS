# 근거: y1=is15-1★★★(증상부터 물어봄) y2=is15-2★(가까운 병원·진료 시간 찾아 보냄→"~대요") y3=is15-3★★(죽 배달, 생색 X) y4=is15-4★★(많이 아파 보이면 병원에 데려감) y5=is15-5★★★(귀찮은 게 많은 사람이 말없이 와 있음). "약부터 사 옴"은 is04에 있어 안 씀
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
TITLE = ('내가 아플 때', '잇팁이 하는 일')
ENDNOTE = None
LINES = [
 ('y1', '[calm] 아프다고 하면 잇팁은 "괜찮아?"보다 증상부터 물어봐요. 언제부터, 어디가 아픈지요.', '아프다고 하면 잇팁은 "괜찮아?"보다\n증상부터 물어봐요. 언제부터, 어디가 아픈지요.'),
 ('y2', '[impressed] 그다음엔 집 근처 병원을 찾아서, 진료 시간까지 확인해 보내 준대요.', '그다음엔 집 근처 병원을 찾아서,\n진료 시간까지 확인해 보내 준대요.'),
 ('y3', '[warm] 죽은 배달로 바로 보내 줘요. 생색은 하나도 안 내고요.', '죽은 배달로 바로 보내 줘요.\n생색은 하나도 안 내고요.'),
 ('y4', '[serious] 많이 아파 보이면요? 그땐 말 안 하고 그냥 병원에 데려가요.', '많이 아파 보이면요?\n그땐 말 안 하고 그냥 병원에 데려가요.'),
 ('y5', '[warm] 평소엔 귀찮은 게 그렇게 많은 사람이, 당신이 아프다니까 말없이 문 앞에 와 있어요.', '평소엔 귀찮은 게 그렇게 많은 사람이,\n당신이 아프다니까 말없이 문 앞에 와 있어요.'),
]
def pages(E):
    return {
     'y1': beat(E, '"괜찮아?"보다', '증상부터 질문', None, None, 0.5, two1=('girl_n_entp_sick', 'istp_standing_centered_hands_in'), two2=('girl_n_entp_sick', 'istp_n_a_notes')),
     'y2': beat(E, '병원 검색', '진료 시간까지', 'istp_holding_a_smartphone_typing', 'istp_holding_a_phone_with2', 0.5),
     'y3': beat(E, '죽 배달', '생색 0', 'istp_n_a_porridge', 'istp_looking_away_and_whistling', 0.45, rs=150),
     'y4': beat(E, '많이 아파 보이면', '말없이 병원행', 'girl_n_entp_sick', 'istp_n_a_car_keys', 0.45, ts=110),
     'y5': beat(E, '귀찮은 게 많은 사람', '문 앞에 와 있음', 'istp_lying_face_down_flat', 'istp_n_a_door', 0.5, ts=105),
    }
