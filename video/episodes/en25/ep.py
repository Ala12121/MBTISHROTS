# 근거(research/entp_more_b.md en25): h1=1·2 ★★(정리글이라 ~대요) h2=3·4·5·6 ★★★(정리글 3+관찰 1) h3=7 ★(~대요) h4=8 ★(~대요) h5=h2에서 나온 칭찬 펀치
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
TITLE = ('엔팁 방·집 특', '놀러 가 보면')
ENDNOTE = None
LINES = [
 ('h1', '[playful] 엔팁 집은 갈 때마다 조금씩 달라져 있대요. 기분 따라 가구 배치를 바꾸거든요.', '엔팁 집은 갈 때마다 조금씩 달라져 있대요.\n기분 따라 가구 배치를 바꾸거든요.'),
 ('h2', '[impressed] 그리고 꼭 하나씩, "이건 뭐야?" 싶은 특이한 소품이 있어요.', '그리고 꼭 하나씩,\n"이건 뭐야?" 싶은 특이한 소품이 있어요.'),
 ('h3', '[deadpan] 손님이 온다고 하면요? 손님 눈에 보이는 데만 치운대요.', '손님이 온다고 하면요?\n손님 눈에 보이는 데만 치운대요.'),
 ('h4', '[playful] 새 노트는 자꾸 사 오는데, 앞에 몇 장만 써 있대요.', '새 노트는 자꾸 사 오는데,\n앞에 몇 장만 써 있대요.'),
 ('h5', '[warm] 대신 놀러 가면, 소품마다 얽힌 썰을 다 풀어 줘요. 집 구경이 제일 재밌는 집이에요.', '대신 놀러 가면, 소품마다 얽힌 썰을 다 풀어 줘요.\n집 구경이 제일 재밌는 집이에요.'),
]
def pages(E):
    return {
     'h1': beat(E, '갈 때마다', '배치가 바뀜', 'girl_head_tilted_to_the', 'entp_n_b_move_sofa', 0.45),
     'h2': beat(E, '"이건 뭐야?"', '특이한 소품', 'girl_holding_a_big_magnifying', 'entp_n_b_odd_decor', 0.5),
     'h3': beat(E, '손님 온대', '보이는 데만 치움', 'entp_frozen_stiff_like_a', 'entp_n_b_shove_closet', 0.45, rs=110),
     'h4': beat(E, '새 노트', '앞 몇 장만', 'entp_holding_a_small_plain', 'entp_n_b_notes', 0.5),
     'h5': beat(E, '소품마다', '썰이 있음', 'entp_n_b_odd_decor', None, 0.4, two2=('entp_n_trivia', 'girl_n_entp_amazed')),
    }
