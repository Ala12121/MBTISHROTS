# 근거(research/istp_more_c.md is35): r1=①②③⑨ ★★★ r2=②①④ ★★ r3=④ ★(~대요) r4=⑤⑥⑦ ★★ r5=②④⑧ ★★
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
TITLE = ('잇팁한테', '부탁하면')
ENDNOTE = None
LINES = [
 ('r1', '[calm] 잇팁한테 뭘 고쳐 달라고 하면, 대답보다 공구가 먼저 나와요.', '잇팁한테 뭘 고쳐 달라고 하면,\n대답보다 공구가 먼저 나와요.'),
 ('r2', '[playful] 평소엔 그렇게 귀찮아하면서, 부탁받은 일은 이상하게 빨리 끝내요.', '평소엔 그렇게 귀찮아하면서,\n부탁받은 일은 이상하게 빨리 끝내요.'),
 ('r3', '[deadpan] 가끔은 거절하고 설명하는 게 더 귀찮아서, 그냥 해 주고 끝낸대요.', '가끔은 거절하고 설명하는 게 더 귀찮아서,\n그냥 해 주고 끝낸대요.'),
 ('r4', '[calm] 근데 자기 부탁은 거의 안 해요. 그냥 혼자 해 버리거든요.', '근데 자기 부탁은 거의 안 해요.\n그냥 혼자 해 버리거든요.'),
 ('r5', '[warm] 그러니까 귀찮음이 많은 잇팁이 직접 와서 고쳐 줬다면, 그건 꽤 큰 마음이에요.', '그러니까 귀찮음이 많은 잇팁이 직접 와서\n고쳐 줬다면, 그건 꽤 큰 마음이에요.'),
]
def pages(E):
    return {
     'r1': beat(E, '"이거 고장 났어…"', '공구부터 꺼냄', 'girl_n_istp_c_request', 'istp_n_c_toolbox', 0.5, ts=105),
     'r2': beat(E, '평소: 귀찮음', '부탁: 빨리 끝냄', 'istp_lying_in_bed_under', 'istp_sitting_and_fixing_a', 0.45),
     'r3': beat(E, '거절 + 설명', '더 귀찮음', 'istp_centered_turning_his_body', 'istp_rolling_up_his_sleeves', 0.5),
     'r4': beat(E, '잇팁의 부탁', '거의 없음', 'girl_head_tilted_to_the', 'istp_carrying_a_tall_stack', 0.45),
     'r5': beat(E, '직접 와서 고쳐 줌', '= 꽤 큰 마음', 'istp_faint_satisfied_smile_eyes', 'istp_holding_a_big_heart', 0.55, ts=105),
    }
