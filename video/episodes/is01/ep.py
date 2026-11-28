# 근거: k1=858(잔소리·고쳐라 없음) k2=859(화 안 내고 진정시켜 줌) k3=862(큰일은 말없이 다 알아봄) k4=864(직접 만들어 줌) k5=418(밖 일 집에 안 가져옴)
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
TITLE = ('잇팁 배우자가', '좋은 이유')
ENDNOTE = None
LINES = [
 ('k1', '[warm] 잇팁 배우자랑 살면요, "이거 고쳐" 소리를 거의 안 들어요.', '잇팁 배우자랑 살면요,\n"이거 고쳐" 소리를 거의 안 들어요.'),
 ('k2', '[calm] 내가 실수해서 허둥대면, 혼내기 전에 "괜찮아, 진정해"부터 해요.', '내가 실수해서 허둥대면,\n혼내기 전에 "괜찮아, 진정해"부터 해요.'),
 ('k3', '[impressed] 이사나 결혼 준비 같은 큰일은, 말도 없이 혼자 다 알아봐 놨고요.', '이사나 결혼 준비 같은 큰일은,\n말도 없이 혼자 다 알아봐 놨고요.'),
 ('k4', '[warm] 좋아하는 사람한텐 케이크도 직접 만들어 줘요. 사 오는 게 아니라요.', '좋아하는 사람한텐 케이크도\n직접 만들어 줘요. 사 오는 게 아니라요.'),
 ('k5', '[playful] 밖에서 무슨 일이 있었는지는, 집에선 절대 몰라요. 늘 같은 얼굴이라서요.', '밖에서 무슨 일이 있었는지는\n집에선 절대 몰라요. 늘 같은 얼굴이라서요.'),
]
def pages(E):
    return {
     'k1': beat(E, '"이거 고쳐"', '거의 안 들음', 'girl_head_tilted_to_the', 'istp_leaning_back_relaxed_with', 0.5),
     'k2': beat(E, '실수함', '"괜찮아, 진정해"', 'girl_surrounded_by_scribbled_spiral', 'istp_one_arm_stretched_out', 0.42, rs=115),
     'k3': beat(E, '이사 · 결혼 준비', '이미 다 알아봄', 'istp_standing_centered_hands_in', 'istp_n_binder', 0.5, ts=110),
     'k4': beat(E, '케이크', '직접 만듦', 'girl_n_istp_touched', 'istp_n_cake', 0.35, two2=('girl_n_istp_touched', 'istp_n_cake')),
     'k5': beat(E, '밖에서 무슨 일이?', '집에선 늘 같은 얼굴', 'istp_seen_from_the_side', 'istp_facing_front_deadpan_two', 0.55, ts=110, rs=110),
    }
