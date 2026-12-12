# 근거(research/entp_more_b.md en30): g1=1·2·3·4 ★★★ g2=5·6 ★★ g3=5·7·8 ★★ g4=5 ★(~대요) g5=9 ★(~대요)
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
TITLE = ('엔팁이 의외로', '잘하는 것')
ENDNOTE = None
LINES = [
 ('g1', '[surprised] 엔팁, 의외로 아이들이랑 엄청 잘 놀아요. 눈높이가 딱 맞거든요.', '엔팁, 의외로 아이들이랑 엄청 잘 놀아요.\n눈높이가 딱 맞거든요.'),
 ('g2', '[impressed] 어디에 던져 놔도 적응이 빨라요. 새 동네, 새 일터도 금방 내 집 같아요.', '어디에 던져 놔도 적응이 빨라요.\n새 동네, 새 일터도 금방 내 집 같아요.'),
 ('g3', '[calm] 어려운 걸 쉽게 풀어서 설명하는 것도 잘해요.', '어려운 걸 쉽게 풀어서\n설명하는 것도 잘해요.'),
 ('g4', '[warm] 남의 장점을 귀신같이 찾아서, 대놓고 칭찬해 준대요.', '남의 장점을 귀신같이 찾아서,\n대놓고 칭찬해 준대요.'),
 ('g5', '[playful] 그리고 오글거리는 말도, 엔팁이 하면 이상하게 안 오글거린대요.', '그리고 오글거리는 말도,\n엔팁이 하면 이상하게 안 오글거린대요.'),
]
def pages(E):
    return {
     'g1': beat(E, '의외로', '아이들이랑 잘 놂', 'entp_innocent_bright_clueless_smile', 'entp_n_b_kids', 0.4, rs=115),
     'g2': beat(E, '어디서든', '적응 빠름', 'entp_frozen_stiff_like_a', 'entp_n_b_new_place', 0.4),
     'g3': beat(E, '어려운 것도', '쉽게 설명', 'girl_surrounded_by_scribbled_spiral', 'entp_n_explain', 0.45),
     'g4': beat(E, '남의 장점', '찾아서 칭찬', 'girl_bowing_slightly_with_an', None, 0.45, two2=('entp_n_thumbsup', 'girl_centered_hands_clasped_near')),
     'g5': beat(E, '오글거리는 말', '엔팁이 하면 괜찮음', 'girl_fanning_herself_with_one', 'entp_smug_know_it_all', 0.5, rs=110),
    }
