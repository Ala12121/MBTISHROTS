# 근거(research/entp_more_a.md): a1=en15-1★★(아프다 하면 걱정보다 질문·병원부터) a2=en15-2★(증상 듣고 약까지 골라 줌→"~래요") a3=en15-3★(썸 상대 감기에 플러팅→"~래요") a4=en15-4★★(정작 자기가 아프면 말없이 잠) a5=en15-5★★(진짜 많이 아프면 곁을 지킴)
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
TITLE = ('내가 아플 때', '엔팁이 하는 일')
ENDNOTE = None
LINES = [
 ('a1', '[playful] 엔팁한테 "나 아파" 하면, 질문부터 나와요. "어디가? 언제부터? 병원은?"', '엔팁한테 "나 아파" 하면, 질문부터 나와요.\n"어디가? 언제부터? 병원은?"'),
 ('a2', '[deadpan] 증상을 다 듣고 나면, 먹을 약까지 골라 준대요.', '증상을 다 듣고 나면,\n먹을 약까지 골라 준대요.'),
 ('a3', '[playful] 썸 타는 사람이 감기에 걸리면요? "감기 내가 가져갈게" 하면서 장난을 건대요.', '썸 타는 사람이 감기에 걸리면요?\n"감기 내가 가져갈게" 하면서 장난을 건대요.'),
 ('a4', '[deadpan] 정작 자기가 아플 땐, 아무 말 없이 잠만 자요. 아프다는 말은 나중에 들어요.', '정작 자기가 아플 땐, 아무 말 없이 잠만 자요.\n아프다는 말은 나중에 들어요.'),
 ('a5', '[warm] 그래도 내가 진짜 많이 아프면, 그땐 질문 대신 옆에 있어 줘요.', '그래도 내가 진짜 많이 아프면,\n그땐 질문 대신 옆에 있어 줘요.'),
]
def pages(E):
    return {
     'a1': beat(E, '"나 아파"', '"어디가? 병원은?"', 'girl_n_entp_sick', 'entp_leaning_forward_with_big', 0.4, rs=120),
     'a2': beat(E, '증상 다 듣고', '약까지 골라 줌', 'entp_n_a_check', 'entp_n_a_doctor', 0.4),
     'a3': beat(E, '썸 상대가 감기', '"감기 내가 가져갈게"', 'girl_n_entp_sick', 'entp_n_a_tease', 0.4, rs=110),
     'a4': beat(E, '정작 자기가 아프면', '말없이 잠수', 'entp_tired_with_dark_circles', 'entp_n_a_sick_sleep', 0.35, ts=110),
     'a5': beat(E, '진짜 많이 아프면', '옆에 있어 줌', 'girl_n_entp_sick', 'entp_n_a_care', 0.45),
    }
