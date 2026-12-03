# 근거: z1=is16-1★★★(위로가 제일 어려움) z2=is16-2★★★(첫마디가 원인 질문) z3=is16-3★★★(다음 날 문제 해결돼 있음) z4=is16-4★★★(원하는 위로를 콕 집으면 그대로 해 줌) z5=is16-5★(관심 없으면 해결책도 안 줌→"~대요"). "공감 능력 없음" 같은 말은 안 씀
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
TITLE = ('내가 울 때', '잇팁의 위로법')
ENDNOTE = None
LINES = [
 ('z1', '[calm] 내가 울면 잇팁은 겉으론 조용해도, 속으론 비상이에요. 위로가 세상에서 제일 어렵거든요.', '내가 울면 잇팁은 겉으론 조용해도, 속으론\n비상이에요. 위로가 세상에서 제일 어렵거든요.'),
 ('z2', '[calm] 그래서 첫마디가 "왜, 무슨 일인데?"예요. 원인을 알아야 도와줄 수 있어서요.', '그래서 첫마디가 "왜, 무슨 일인데?"예요.\n원인을 알아야 도와줄 수 있어서요.'),
 ('z3', '[impressed] 그리고 다음 날 보면, 나를 울게 만든 그 문제가 조용히 해결돼 있어요.', '그리고 다음 날 보면, 나를 울게 만든\n그 문제가 조용히 해결돼 있어요.'),
 ('z4', '[playful] "그냥 내 편 들어서 같이 욕해 줘." 이렇게 콕 집어 말하면, 그대로 해 줘요.', '"그냥 내 편 들어서 같이 욕해 줘."\n이렇게 콕 집어 말하면, 그대로 해 줘요.'),
 ('z5', '[warm] 잇팁이 해결책을 내놓는다는 건 관심이 있다는 뜻이에요. 관심 없는 사람한텐 해결책도 안 준대요.', '잇팁이 해결책을 내놓는다는 건 관심이 있다는 뜻.\n관심 없는 사람한텐 해결책도 안 준대요.'),
]
def pages(E):
    return {
     'z1': beat(E, '내가 울면', '속으로 비상', 'girl_hugging_a_pillow_tightly', 'istp_n_a_panic', 0.45),
     'z2': beat(E, '"왜, 무슨 일인데?"', '원인부터', 'istp_sitting_behind_a_small', 'istp_rolling_up_his_sleeves', 0.55, ts=110),
     'z3': beat(E, '다음 날', '문제 해결돼 있음', 'istp_sitting_and_fixing_a', 'girl_n_istp_touched', 0.45),
     'z4': beat(E, '"같이 욕해 줘"', '그대로 해 줌', 'girl_centered_whining_and_pleading', 'istp_n_a_side_angry', 0.5),
     'z5': beat(E, '해결책 =', '관심 있다는 뜻', 'istp_pointing_with_a_small', 'istp_giving_a_small_polite', 0.5),
    }
