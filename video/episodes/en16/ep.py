# 근거(research/entp_more_a.md): c1=en16-1★★★(울면 이유부터 물음) c2=en16-2★★★(해결책이 줄줄이) c3=en16-3★★("그냥 들어 줘" 말하면 그렇게 함→"~래요") c4=en16-4★★(말 대신 맛있는 거·기분전환→"~래요") c5=en16-5★(먼저 울어 버려서 같이 못 운다→"~래요")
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
TITLE = ('내가 울 때', '엔팁의 위로법')
ENDNOTE = None
LINES = [
 ('c1', '[calm] 내가 울면, 엔팁 첫마디는 "왜? 무슨 일인데?" 이유부터 들어야 해요.', '내가 울면, 엔팁 첫마디는 "왜? 무슨 일인데?"\n이유부터 들어야 해요.'),
 ('c2', '[playful] 다 듣고 나면, 해결책이 줄줄이 나와요. 첫째, 둘째, 셋째.', '다 듣고 나면, 해결책이 줄줄이 나와요.\n첫째, 둘째, 셋째.'),
 ('c3', '[warm] 그럴 땐 "지금은 그냥 들어 줘" 하고 말해 주세요. 그러면 진짜 그렇게 한대요.', '그럴 땐 "지금은 그냥 들어 줘" 하고 말해 주세요.\n그러면 진짜 그렇게 한대요.'),
 ('c4', '[cheerful] 말 대신 이렇게 위로하기도 한대요. "일단 맛있는 거 먹으러 가자."', '말 대신 이렇게 위로하기도 한대요.\n"일단 맛있는 거 먹으러 가자."'),
 ('c5', '[warm] 사실 엔팁도 같이 울고 싶대요. 내가 먼저 울어 버려서, 못 우는 것뿐이래요.', '사실 엔팁도 같이 울고 싶대요.\n내가 먼저 울어 버려서, 못 우는 것뿐이래요.'),
]
def pages(E):
    return {
     'c1': beat(E, '내가 울면', '"왜? 무슨 일인데?"', 'girl_centered_whining_and_pleading', 'entp_n_a_check', 0.35, rs=120),
     'c2': beat(E, '다 듣고 나면', '해결책 1, 2, 3', 'entp_lips_pressed_tightly_shut', 'entp_n_spreadsheet', 0.4),
     'c3': beat(E, '"그냥 들어 줘"', '진짜 들어 줌', 'girl_hugging_a_pillow_tightly', 'entp_lips_pressed_tightly_shut', 0.45),
     'c4': beat(E, '말 대신', '"맛있는 거 먹자"', 'girl_hugging_a_pillow_tightly', 'entp_n_a_snack', 0.4),
     'c5': beat(E, '사실 엔팁도', '같이 울고 싶음', 'girl_centered_whining_and_pleading', 'entp_n_a_teary', 0.35),
    }
