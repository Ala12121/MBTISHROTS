# 근거(research/entp_more_a.md): p1=en12-1★★★(놀리는 게 호감인지 장난인지 헷갈림) p2=en12-2★★(나한테만 유독 장난) p3=en12-3★★(표정 굳으면 바로 수위 조절) p4=en12-4★★★(관심 있으면 칼답) p5=en12-5★(부탁 안 하는 엔팁이 부탁하면 마음 있음→"~래요")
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
TITLE = ('엔팁 썸,', '헷갈릴 때')
ENDNOTE = None
LINES = [
 ('p1', '[playful] 엔팁 썸이 헷갈리는 이유? 놀리는 게 호감인지, 그냥 장난인지 모르겠거든요.', '엔팁 썸이 헷갈리는 이유? 놀리는 게\n호감인지, 그냥 장난인지 모르겠거든요.'),
 ('p2', '[calm] 구분법이요? 남들 말고 나한테만 유독 장난을 건다면, 그건 신호예요.', '남들 말고 나한테만 유독 장난을 건다면,\n그건 신호예요.'),
 ('p3', '[warm] 장난치다 내 표정이 굳으면, 바로 "기분 나빴어?" 하고 물어봐요.', '장난치다 내 표정이 굳으면,\n바로 "기분 나빴어?" 하고 물어봐요.'),
 ('p4', '[impressed] 답장 느리기로 유명한 엔팁이, 나한테만 칼답이다? 거의 확실해요.', '답장 느리기로 유명한 엔팁이,\n나한테만 칼답이다? 거의 확실해요.'),
 ('p5', '[surprised] 부탁 안 하는 엔팁이 "이거 좀 해 줘" 하기 시작하면, 꽤 마음 있는 거래요.', '부탁 안 하는 엔팁이 "이거 좀 해 줘"\n하기 시작하면, 꽤 마음 있는 거래요.'),
]
def pages(E):
    return {
     'p1': beat(E, '놀리는 거 = 호감?', '구분 불가', 'girl_head_tilted_to_the', 'entp_n_a_tease', 0.5, ts=110),
     'p2': beat(E, '남들한텐 적당히', '나한테만 유독', 'entp_innocent_bright_clueless_smile', None, 0.5, two2=('entp_n_a_tease', 'girl_head_tilted_to_the')),
     'p3': beat(E, '내 표정이 굳으면', '"기분 나빴어?"', 'girl_centered_sulking_with_puffed', 'entp_n_a_check', 0.45, rs=135),
     'p4': beat(E, '답장 느린 엔팁이', '나한테만 칼답', 'entp_lying_limp_and_sprawled', 'entp_holding_up_a_smartphone', 0.5),
     'p5': beat(E, '부탁 절대 안 함', '"이거 좀 해 줘"', 'entp_arms_crossed_tightly_stubborn', 'entp_n_a_favor', 0.55, rs=135),
    }
