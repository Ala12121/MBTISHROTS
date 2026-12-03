# 근거: x1=is14-1★★★(초반보다 점점 다정해짐) x2=is14-2★★★(초반 질문 폭탄=파악 중) x3=is14-3★★★(확신 서면 표현 확 늘어남) x4=is14-4★(1년 뒤 가족처럼, 현실 얘기→"~대요") x5=is14-5★(칭찬 계속 → "나 F야"→"~대요")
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
TITLE = ('연애 초반 잇팁', 'vs 1년 뒤 잇팁')
ENDNOTE = None
LINES = [
 ('x1', '[playful] 보통 연애는 초반이 제일 달달하죠? 잇팁은 거꾸로 가요. 갈수록 다정해져요.', '보통 연애는 초반이 제일 달달하죠?\n잇팁은 거꾸로 가요. 갈수록 다정해져요.'),
 ('x2', '[calm] 연애 초반엔 질문이 엄청 많아요. 당신이 어떤 사람인지 파악하는 중이거든요.', '연애 초반엔 질문이 엄청 많아요.\n당신이 어떤 사람인지 파악하는 중이거든요.'),
 ('x3', '[surprised] 그 시기엔 표현이 적은데, 확신이 서는 순간부터 이모티콘까지 확 늘어요.', '그 시기엔 표현이 적은데, 확신이 서는\n순간부터 이모티콘까지 확 늘어요.'),
 ('x4', '[warm] 1년쯤 지나면 당신을 가족처럼 여겨서, 결혼이나 진로 같은 현실 얘기를 꺼낸대요.', '1년쯤 지나면 당신을 가족처럼 여겨서,\n결혼이나 진로 같은 현실 얘기를 꺼낸대요.'),
 ('x5', '[playful] 칭찬을 계속 해 줬더니, 이제는 자기 입으로 "나 F야" 하고 다닌대요.', '칭찬을 계속 해 줬더니, 이제는\n자기 입으로 "나 F야" 하고 다닌대요.'),
]
def pages(E):
    return {
     'x1': beat(E, '보통: 초반이 달달', '잇팁: 갈수록 다정', 'girl_centered_hands_clasped_near', 'istp_holding_a_big_heart', 0.4, ts=110, rs=115),
     'x2': beat(E, '초반: 질문 폭탄', '파악하는 중', 'istp_n_a_notes', 'istp_a_light_bulb_turning', 0.5),
     'x3': beat(E, '초반: 표현 적음', '확신 서면 폭발', 'istp_facing_front_deadpan_two', 'istp_holding_a_phone_overflowing', 0.45),
     'x4': beat(E, '1년 뒤', '결혼·진로 얘기', 'istp_sitting_cross_legged_calmly', 'istp_pointing_with_a_small', 0.4),
     'x5': beat(E, '칭찬 계속 했더니', '"나 F야"', 'girl_n_enfp_thumbsup', 'istp_chest_puffed_out_proudly', 0.5, ts=110, rs=150),
    }
