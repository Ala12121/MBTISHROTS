# 근거(research/entp_more_a.md): s1=en17-1★★(서운하다 하면 이유부터 물음) s2=en17-2★★(따지려는 게 아니라 이해해야 고침) s3=en17-3★("알아서 해"가 제일 어렵대요) s4=en17-4★★(콕 집어 말하면 바로 고침) s5=en17-5★★(그날그날 바로 말하기)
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
TITLE = ('엔팁한테', '서운하다고 말하면')
ENDNOTE = None
LINES = [
 ('s1', '[playful] 엔팁한테 "나 서운해" 하면, 첫마디는 이거예요. "어떤 게? 정확히?"', '엔팁한테 "나 서운해" 하면,\n첫마디는 이거예요. "어떤 게? 정확히?"'),
 ('s2', '[calm] 따지려는 게 아니에요. 이유를 알아야 고칠 수 있다고 생각하거든요.', '따지려는 게 아니에요. 이유를 알아야\n고칠 수 있다고 생각하거든요.'),
 ('s3', '[deadpan] 그래서 엔팁한테 제일 어려운 말이 "알아서 해"래요. 뭘 알아서 할지 모르거든요.', '엔팁한테 제일 어려운 말이 "알아서 해"래요.\n뭘 알아서 할지 모르거든요.'),
 ('s4', '[warm] 대신 "연락 한 번만 더 해 줘"처럼 콕 집어 말하면, 의외로 바로 고쳐요.', '대신 "연락 한 번만 더 해 줘"처럼\n콕 집어 말하면, 의외로 바로 고쳐요.'),
 ('s5', '[cheerful] 서운한 건 쌓지 말고 그날 말해 주세요. 그날 말하면, 그날 풀려요.', '서운한 건 쌓지 말고 그날 말해 주세요.\n그날 말하면, 그날 풀려요.'),
]
def pages(E):
    return {
     's1': beat(E, '"나 서운해"', '"어떤 게? 정확히?"', 'girl_centered_sulking_with_puffed', 'entp_leaning_forward_with_big', 0.5, rs=115),
     's2': beat(E, '따지는 거 아님', '고치려고 묻는 중', 'entp_n_debate', 'entp_n_fixing', 0.45),
     's3': beat(E, '"알아서 해"', '???', 'girl_calmly_saying_a_one', 'entp_frozen_stiff_like_a', 0.5, rs=160),
     's4': beat(E, '"연락 한 번만 더"', '바로 고침', 'girl_holding_up_her_phone', 'entp_holding_a_smartphone_right', 0.55, ts=110),
     's5': beat(E, '서운함은 그날 바로', '그날 풀림', None, None, 0.5, ts=110, two1=('girl_centered_sulking_with_puffed', 'entp_n_a_check'), two2=('girl_centered_had_a_bright', 'entp_n_heart_eyes')),
    }
