# 근거(research/istp_more_c.md is32): t1=①③⑥⑧⑫⑤ ★★★ t2=② ★(~대요) t3=①④⑤⑥ ★★★ t4=①⑧ ★★ t5=⑨⑩ ★★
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
TITLE = ('단톡방 속', '잇팁 특')
ENDNOTE = None
LINES = [
 ('t1', '[playful] 단톡방에 메시지가 백 개 쌓여도, 잇팁은 조용히 읽기만 해요.', '단톡방에 메시지가 백 개 쌓여도,\n잇팁은 조용히 읽기만 해요.'),
 ('t2', '[deadpan] 이유를 물어보면, 대화가 너무 빨리 올라가서 낄 타이밍을 놓친 거래요.', '이유를 물어보면, 대화가 너무 빨리 올라가서\n낄 타이밍을 놓친 거래요.'),
 ('t3', '[calm] 약속 정할 때도 내내 조용하다가, 정해진 시간엔 딱 맞춰 나타나요.', '약속 정할 때도 내내 조용하다가,\n정해진 시간엔 딱 맞춰 나타나요.'),
 ('t4', '[impressed] 대신 누가 이름을 콕 집어서 부르면, 그땐 바로 대답해요.', '대신 누가 이름을 콕 집어서 부르면,\n그땐 바로 대답해요.'),
 ('t5', '[playful] 그리고 자기 말에 아무도 답을 안 해도, 하나도 안 서운해요. 본인도 그러니까요.', '그리고 자기 말에 아무도 답을 안 해도,\n하나도 안 서운해요. 본인도 그러니까요.'),
]
def pages(E):
    return {
     't1': beat(E, '안 읽은 톡 100', '읽기만 함', 'istp_holding_a_phone_overflowing', 'istp_still_deadpan_flat_eyes', 0.5),
     't2': beat(E, '왜 조용해?', '타이밍 놓침', 'girl_head_tilted_to_the', 'istp_n_c_scroll_dizzy', 0.35),
     't3': beat(E, '약속 정할 땐 조용', '시간 맞춰 등장', 'istp_seen_from_the_side', 'istp_n_c_relaxed_wave', 0.5, ts=110),
     't4': beat(E, '"잇팁아?"', '바로 답장', 'girl_cupping_one_hand_beside', 'istp_holding_a_phone_with', 0.5),
     't5': beat(E, '내 톡에 무응답', '안 서운함', 'istp_sitting_and_typing_on', 'istp_leaning_back_relaxed_with', 0.45),
    }
