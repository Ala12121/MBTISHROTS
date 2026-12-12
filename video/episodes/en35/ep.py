# 근거(research/entp_more_c.md en35): r1=1·2·5 ★★ r2=1·2·3·4 ★★★ r3=2·3·7·8 ★★★ r4=9 ★(~대요) r5=1·10·11 ★★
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
TITLE = ('엔팁한테', '부탁하면')
ENDNOTE = None
LINES = [
 ('r1', '[playful] 엔팁한테 부탁하면, 일단 투덜투덜해요. "아, 꼭 필요할 때만 부르지?"', '엔팁한테 부탁하면, 일단 투덜투덜해요.\n"아, 꼭 필요할 때만 부르지?"'),
 ('r2', '[playful] 근데 그 말을 하면서, 이미 신발을 신고 있어요.', '근데 그 말을 하면서,\n이미 신발을 신고 있어요.'),
 ('r3', '[warm] 아끼는 사람 부탁이면 더해요. 부탁한 것보다, 훨씬 많이 해 주거든요.', '아끼는 사람 부탁이면 더해요.\n부탁한 것보다, 훨씬 많이 해 주거든요.'),
 ('r4', '[playful] 하나 부탁했을 뿐인데, "이것도 해 보자, 저것도 해 보자." 아이디어가 줄줄이 따라온대요.', '하나 부탁했을 뿐인데, "이것도 해 보자!"\n아이디어가 줄줄이 따라온대요.'),
 ('r5', '[playful] 그리고 다 해 놓고, 티는 꼭 내요. "그거 누가 해 줬더라?"', '그리고 다 해 놓고, 티는 꼭 내요.\n"그거 누가 해 줬더라?"'),
]
def pages(E):
    return {
     'r1': beat(E, '"부탁 하나만…"', '"필요할 때만 부르지?"', 'girl_n_istp_c_request', 'entp_unimpressed_flat_face_half', 0.45, rs=105),
     'r2': beat(E, '입: 투덜투덜', '발: 이미 출발', 'entp_n_c_shoes', 'entp_dashing_forward_fast_with', 0.5),
     'r3': beat(E, '부탁: 1개', '해 준 것: 한가득', 'entp_n_fixing', 'entp_n_b_cart_full', 0.45),
     'r4': beat(E, '부탁 1개', '아이디어 +3', 'entp_n_trivia', 'entp_n_explain', 0.45),
     'r5': beat(E, '다 해 놓고', '생색은 살짝', 'entp_brushing_off_both_hands', 'entp_pure_white_background_no', 0.45),
    }
