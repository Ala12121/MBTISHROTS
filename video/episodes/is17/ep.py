# 근거: r1=is17-1★★(삐진 건 아는데 이유는 모름) r2=is17-2★★★(콕 집어 말하기) r3=is17-3★★★(다음부터 진짜 안 함) r4=is17-4★★★(툴툴대기만 하면 마음이 줄어듦) r5=is17-5★(새벽 4시까지 다 들어줌→"~대요")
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
TITLE = ('잇팁한테', '서운하다고 말하면')
ENDNOTE = None
LINES = [
 ('r1', '[playful] 잇팁한테 서운한 티만 내면요, 삐진 건 알아채요. 근데 왜 삐졌는지는 몰라요.', '잇팁한테 서운한 티만 내면요, 삐진 건 알아채요.\n근데 왜 삐졌는지는 몰라요.'),
 ('r2', '[calm] 그러니까 돌려 말하지 말고 콕 집어서요. "어제 그 말이 서운했어." 이렇게요.', '그러니까 돌려 말하지 말고 콕 집어서요.\n"어제 그 말이 서운했어." 이렇게요.'),
 ('r3', '[impressed] 그럼 "아, 그랬구나" 하고 끝인 것 같죠? 다음부터 그거, 진짜 안 해요.', '그럼 "아, 그랬구나" 하고 끝인 것 같죠?\n다음부터 그거, 진짜 안 해요.'),
 ('r4', '[serious] 반대로 이유는 말 안 하고 툴툴대기만 하면, 맞춰 주고 싶은 마음이 오히려 줄어들어요.', '반대로 이유는 말 안 하고 툴툴대기만 하면,\n맞춰 주고 싶은 마음이 오히려 줄어들어요.'),
 ('r5', '[warm] 새벽에 서운하다고 전화했더니, 일찍 일어나야 하는 날인데도 네 시까지 다 들어줬대요.', '새벽에 서운하다고 전화했더니, 일찍 일어나야\n하는 날인데도 네 시까지 다 들어줬대요.'),
]
def pages(E):
    return {
     'r1': beat(E, '삐진 건 앎', '이유는 모름', 'girl_centered_sulking_with_puffed', 'istp_head_and_small_shoulders', 0.5),
     'r2': beat(E, '돌려 말하기', '콕 집어서', 'girl_fanning_herself_with_one', 'girl_wearing_round_glasses_lecturing', 0.45),
     'r3': beat(E, '"아, 그랬구나"', '다음부터 진짜 안 함', 'istp_bowing_sincerely_with_both', 'istp_centered_standing_stiff_like', 0.55, rs=110),
     'r4': beat(E, '이유 없이 툴툴', '마음이 줄어듦', 'girl_surrounded_by_scribbled_spiral', 'istp_waving_one_hand_dismissively', 0.5),
     'r5': beat(E, '새벽 서운 전화', '네 시까지 다 들음', 'girl_centered_lying_in_bed', 'istp_n_a_sleepy_call', 0.4, rs=115),
    }
