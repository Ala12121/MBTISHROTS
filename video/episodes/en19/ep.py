# 근거(research/entp_more_a.md): g1=en19-1★★★(고백 한다/기다린다 엔팁끼리 갈림) g2=en19-2★★★(하면 빠름, 2~3번째 만남) g3=en19-3★(확신 서면 청혼 수준→"~래요") g4=en19-4★★(긴 고백보다 짧고 솔직하게) g5=en19-5★★(장난 같은 고백에 진심이 섞임)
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
TITLE = ('엔팁이 고백할 때', '고백 받을 때')
ENDNOTE = None
LINES = [
 ('g1', '[playful] 엔팁은 고백을 할까요, 기다릴까요? 이건 엔팁끼리도 갈려요.', '엔팁은 고백을 할까요, 기다릴까요?\n이건 엔팁끼리도 갈려요.'),
 ('g2', '[excited] 하는 쪽은 빨라요. 세 번 만나면 결판이고, 두 번째 만남에 하기도 해요.', '하는 쪽은 빨라요. 세 번 만나면 결판이고,\n두 번째 만남에 하기도 해요.'),
 ('g3', '[surprised] 진짜 확신이 서면요, 고백이 거의 청혼 수준이래요.', '진짜 확신이 서면요,\n고백이 거의 청혼 수준이래요.'),
 ('g4', '[calm] 반대로 엔팁한테 고백할 땐, 긴 편지보다 짧고 솔직한 한마디가 잘 통해요.', '반대로 엔팁한테 고백할 땐, 긴 편지보다\n짧고 솔직한 한마디가 잘 통해요.'),
 ('g5', '[warm] 그리고 엔팁이 장난처럼 "우리 그냥 사귈까?" 했다면, 그거 장난 아닐 확률이 높아요.', '엔팁이 장난처럼 "우리 그냥 사귈까?" 했다면,\n그거 장난 아닐 확률이 높아요.'),
]
def pages(E):
    return {
     'g1': beat(E, '고백: 한다? 기다린다?', '엔팁끼리도 갈림', 'entp_n_debate', None, 0.45, ts=105, two2=('entp_stepping_forward_boldly_with', 'entp_leaning_back_relaxed_holding')),
     'g2': beat(E, '하는 쪽은', '3번 만나면 결판', 'entp_clenching_both_fists_in', 'entp_dashing_forward_fast_with', 0.3),
     'g3': beat(E, '확신이 서면', '거의 청혼 수준', 'entp_pink_blushing_cheeks_hands', 'entp_n_a_ring', 0.35),
     'g4': beat(E, '긴 편지보다', '"나 너 좋아"', 'girl_n_entp_a_letter', None, 0.5, rs=140, two2=('girl_centered_cheerfully_pointing_up', 'entp_pink_blushing_cheeks_hands')),
     'g5': beat(E, '"우리 그냥 사귈까?"', '장난 아닐 확률 높음', 'entp_n_a_tease', 'entp_n_a_sincere', 0.5, ts=110, rs=115),
    }
