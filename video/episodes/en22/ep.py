# 근거(research/entp_more_b.md en22): b1=1·2·3·4·5·6·7 ★★★ b2=8·1·9·10·11 ★★★ b3=12·10 ★★ b4=3·1·7·6 ★★★ b5=b2에서 나온 칭찬 펀치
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
TITLE = ('엔팁 취미 특', '"요즘은…"')
ENDNOTE = None
LINES = [
 ('b1', '[playful] 엔팁한테 취미를 물어보면, 꼭 "요즘은"으로 시작해요. 자주 바뀌거든요.', '엔팁한테 취미를 물어보면,\n꼭 "요즘은"으로 시작해요. 자주 바뀌거든요.'),
 ('b2', '[excited] 새로운 건 일단 다 해 봐요. 처음 해 보는 그 순간이 제일 신나거든요.', '새로운 건 일단 다 해 봐요.\n처음 해 보는 그 순간이 제일 신나거든요.'),
 ('b3', '[impressed] 배우는 것도 빨라요. 처음인데 금방 그럴듯해져요.', '배우는 것도 빨라요.\n처음인데 금방 그럴듯해져요.'),
 ('b4', '[deadpan] 근데 좀 잘하게 됐다 싶으면, 거기서 흥미가 뚝 떨어져요.', '근데 좀 잘하게 됐다 싶으면,\n거기서 흥미가 뚝 떨어져요.'),
 ('b5', '[warm] 대신 뭘 물어봐도 "나 그거 해 봤어!"가 나와요. 맛보기도 쌓이면 재산이에요.', '대신 뭘 물어봐도 "나 그거 해 봤어!"가 나와요.\n맛보기도 쌓이면 재산이에요.'),
]
def pages(E):
    return {
     'b1': beat(E, '"취미가 뭐야?"', '"요즘은…"', 'girl_cupping_one_hand_beside', 'entp_smug_know_it_all', 0.45, rs=140),
     'b2': beat(E, '새로운 건', '일단 해 봄', 'entp_leaning_forward_with_big', 'entp_n_b_try_all', 0.4),
     'b3': beat(E, '처음인데', '금방 그럴듯', 'entp_innocent_bright_clueless_smile', 'entp_n_b_guitar_pro', 0.4),
     'b4': beat(E, '잘하게 되면', '흥미 뚝', 'entp_n_b_guitar_pro', 'entp_n_b_bored_guitar', 0.5, rs=140),
     'b5': beat(E, '"나 그거 해 봤어!"', '맛보기도 재산', 'girl_n_entp_amazed', 'entp_both_arms_raised_in', 0.55, ts=105),
    }
