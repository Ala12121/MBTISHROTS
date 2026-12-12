# 근거(research/entp_more_a.md): j1=en18-1★★★("질투 안 한다"고 말함) j2=en18-2★★(애인이 고백 받으면 오히려 뿌듯→"~래요") j3=en18-3★★★(나 없이 더 재밌게 놀 때가 질투 버튼) j4=en18-4★★★(질투는 농담·비꼬기로 나옴) j5=en18-5★(너랑 노는 게 제일 재밌다 하면 풀림→"~래요")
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
TITLE = ('엔팁의', '질투 표현법')
ENDNOTE = None
LINES = [
 ('j1', '[playful] 엔팁한테 질투하냐고 물어보면, 대부분 이래요. "질투? 그걸 왜 해?"', '엔팁한테 질투하냐고 물어보면,\n대부분 이래요. "질투? 그걸 왜 해?"'),
 ('j2', '[surprised] 내가 고백을 받아도, 오히려 뿌듯해한대요. "역시 보는 눈은 있네."', '내가 고백을 받아도, 오히려 뿌듯해한대요.\n"역시 보는 눈은 있네."'),
 ('j3', '[calm] 근데 질투 버튼이 딱 하나 있어요. 내가 자기 없이, 더 재밌게 놀았을 때요.', '근데 질투 버튼이 딱 하나 있어요.\n내가 자기 없이, 더 재밌게 놀았을 때요.'),
 ('j4', '[playful] 그럴 땐 농담으로 티가 나요. "와, 둘이 엄청 재밌었나 봐?"', '그럴 땐 농담으로 티가 나요.\n"와, 둘이 엄청 재밌었나 봐?"'),
 ('j5', '[warm] 푸는 법도 간단하대요. "그래도 너랑 노는 게 제일 재밌어."', '푸는 법도 간단하대요.\n"그래도 너랑 노는 게 제일 재밌어."'),
]
def pages(E):
    return {
     'j1': beat(E, '질투해?', '"그걸 왜 해?"', 'girl_head_tilted_to_the', 'entp_smug_know_it_all', 0.5, rs=140),
     'j2': beat(E, '내가 고백 받음', '오히려 뿌듯', 'girl_proudly_holding_up_a', 'entp_both_arms_raised_in', 0.45),
     'j3': beat(E, '질투 버튼', '나 없이 더 재밌게', 'entp_innocent_bright_clueless_smile', 'entp_n_a_peek', 0.4, rs=115),
     'j4': beat(E, '티 나는 방식', ['"둘이 엄청', '재밌었나 봐?"'], 'entp_n_a_peek', 'entp_forced_wide_smile_with', 0.4, rs=115),
     'j5': beat(E, '푸는 법', '"너랑 노는 게 최고"', 'girl_centered_hands_clasped_near', 'entp_n_heart_eyes', 0.4, rs=115),
    }
