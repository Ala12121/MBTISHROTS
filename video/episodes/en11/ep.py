# 근거(research/entp_more_a.md): q1=en11-1★★★(그 사람 취향·SNS부터 연구) q2=en11-2★★★(좋아하는 사람한텐 한없이 잘해 줌, "원래 다정한 줄 안다"는 haun0910) q3=en11-3★★★("안 좋아해" 들으면 반응 갈림) q4=en11-4★★(앞에선 쿨, 뒤에선 혼자 속앓이) q5=q2에서 이어지는 결론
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
TITLE = ('엔팁이', '짝사랑할 때')
ENDNOTE = None
LINES = [
 ('q1', '[playful] 엔팁이 짝사랑하면, 연구부터 해요. 취향, 말투, 인스타까지.', '엔팁이 짝사랑하면, 연구부터 해요.\n취향, 말투, 인스타까지.'),
 ('q2', '[warm] 그 사람한텐 한없이 잘해 줘서, 원래 다정한 사람인 줄 안대요.', '그 사람한텐 한없이 잘해 줘서,\n원래 다정한 사람인 줄 안대요.'),
 ('q3', '[surprised] "너 안 좋아해" 하면? "그럼 나도 안 좋아" 파와 "한 번만 만나 봐" 파로 갈려요.', '"너 안 좋아해" 하면? "그럼 나도 안 좋아" 파와\n"한 번만 만나 봐" 파로 갈려요.'),
 ('q4', '[deadpan] 그 사람이 다른 사람이랑 사귀면, 앞에선 "축하해!", 뒤에선 혼자 속앓이해요.', '그 사람이 다른 사람이랑 사귀면,\n앞에선 "축하해!", 뒤에선 혼자 속앓이해요.'),
 ('q5', '[warm] 나한테만 다정한 엔팁? 원래 다정한 사람 아닐 수도 있어요.', '나한테만 다정한 엔팁?\n원래 다정한 사람 아닐 수도 있어요.'),
]
def pages(E):
    return {
     'q1': beat(E, '짝사랑 시작', '연구부터 함', 'entp_pink_blushing_cheeks_hands', 'entp_hunched_over_a_smartphone', 0.4),
     'q2': beat(E, '그 사람한테만', '한없이 다정', 'entp_n_heart_eyes', None, 0.4, two2=('entp_holding_a_small_gift', 'girl_centered_hands_clasped_near')),
     'q3': beat(E, '"너 안 좋아해"', ['"그럼 나도 안 좋아"', '"한 번만 만나 봐"'], 'girl_calmly_saying_a_one', None, 0.4, rs=105, two2=('entp_arms_crossed_tightly_stubborn', 'entp_reaching_one_arm_forward')),
     'q4': beat(E, '앞에선 "축하해!"', '뒤에선 혼자 속앓이', 'entp_n_thumbsup', 'entp_sitting_alone_on_the', 0.5),
     'q5': beat(E, '나한테만 다정?', '원래 그런 사람 아님', 'girl_head_tilted_to_the', 'entp_pink_blushing_cheeks_hands', 0.45, rs=115),
    }
