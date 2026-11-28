# 근거: j1=841(성과는 내는데 생색·포장 못 함) j2=844(일을 안 넘김) j3=868(사적 질문 안 함, 공사 구분) j4=811(일보다 사람이 힘듦) j5=1021(불났을 땐 제일 침착, 평화로울 땐 제일 철없음)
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
TITLE = ('회사에서 본', '잇팁 특')
ENDNOTE = None
LINES = [
 ('j1', '[playful] 일은 제일 잘해 놓고, 보고는 "다 했습니다" 한 줄이에요.', '일은 제일 잘해 놓고,\n보고는 "다 했습니다" 한 줄이에요.'),
 ('j2', '[calm] 맡은 일은 끝까지 자기가 해요. 남한테 슬쩍 넘기는 법이 없어요.', '맡은 일은 끝까지 자기가 해요.\n남한테 슬쩍 넘기는 법이 없어요.'),
 ('j3', '[calm] 그리고 동료한테 주말에 뭐 했냐고도 안 물어봐요. 회사는 회사거든요.', '그리고 동료한테 주말에 뭐 했냐고도\n안 물어봐요. 회사는 회사거든요.'),
 ('j4', '[deadpan] 그래서 일은 하나도 안 힘든데, 사람이 힘들어요.', '그래서 일은 하나도 안 힘든데,\n사람이 힘들어요.'),
 ('j5', '[impressed] 큰일 터지면 제일 침착한 사람이 잇팁인데, 평화로울 땐 제일 철없는 것도 잇팁이에요.', '큰일 터지면 제일 침착한 사람이 잇팁인데,\n평화로울 땐 제일 철없는 것도 잇팁이에요.'),
]
def pages(E):
    return {
     'j1': beat(E, '일: 완벽', '보고: "다 했습니다"', 'istp_sitting_at_an_office', 'istp_centered_standing_stiff_like', 0.45, rs=110),
     'j2': beat(E, '맡은 일', '끝까지 내가', 'istp_pointing_with_a_small', 'istp_carrying_a_tall_stack', 0.45),
     'j3': beat(E, '"주말에 뭐 했어?"', '안 물어봄', 'girl_cupping_one_hand_beside', 'istp_crossing_both_arms_in', 0.55, ts=110),
     'j4': beat(E, '일: 괜찮음', '사람: 힘듦', 'istp_centered_giving_a_calm', 'istp_lying_face_down_flat', 0.5),
     'j5': beat(E, '비상시: 제일 침착', '평소: 제일 철없음', 'istp_sitting_cross_legged_calmly', 'istp_n_paper_plane', 0.5, ts=110, rs=115),
    }
