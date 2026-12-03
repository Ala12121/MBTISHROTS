# 근거(research/istp_more_c.md is40): z1=①②③④⑤ ★★★ z2=②⑤④ ★★ z3=⑥⑦ ★★ z4=⑤④② ★★ z5=⑤① ★★ (정신건강 소재 X, 생활 장면만)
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
TITLE = ('잇팁이', '스트레스 받으면')
ENDNOTE = None
LINES = [
 ('z1', '[calm] 잇팁은 스트레스를 받으면, 일단 조용히 연락이 끊겨요.', '잇팁은 스트레스를 받으면,\n일단 조용히 연락이 끊겨요.'),
 ('z2', '[playful] 그때 "무슨 일 있어?"를 계속 물어보면, 오히려 더 깊이 숨어요.', '그때 "무슨 일 있어?"를 계속 물어보면,\n오히려 더 깊이 숨어요.'),
 ('z3', '[deadpan] 혼자서 뭘 하냐고요? 게임하고, 드라이브 가고, 실컷 자요.', '혼자서 뭘 하냐고요?\n게임하고, 드라이브 가고, 실컷 자요.'),
 ('z4', '[calm] 힘들었던 얘기는, 다 해결해 놓고 나서야 지나가듯 꺼내요.', '힘들었던 얘기는,\n다 해결해 놓고 나서야 지나가듯 꺼내요.'),
 ('z5', '[warm] 그러니까 잇팁이 조용하면 그냥 두세요. 충전이 끝나면, 아무 일 없었다는 듯 먼저 연락 와요.', '그러니까 잇팁이 조용하면 그냥 두세요. 충전이\n끝나면, 아무 일 없었다는 듯 먼저 연락 와요.'),
]
def pages(E):
    return {
     'z1': beat(E, '스트레스', '연락 끊김', 'istp_holding_a_phone_with2', 'istp_n_c_hood_hide', 0.5),
     'z2': beat(E, '"무슨 일 있어?" ×10', '더 숨음', 'girl_centered_whining_and_pleading', 'istp_lying_in_bed_under', 0.5, ts=105),
     'z3': beat(E, '혼자 뭐 함?', '게임·드라이브·잠', 'istp_sitting_at_an_office', 'istp_n_c_drive', 0.4, rs=115),
     'z4': beat(E, '힘들었던 얘기', '다 끝나고 말함', 'istp_sitting_cross_legged_calmly', 'istp_centered_giving_a_calm', 0.45),
     'z5': beat(E, '충전 중…', '알아서 돌아옴', 'istp_lying_down_comfortably_on', 'istp_n_c_relaxed_wave', 0.45),
    }
