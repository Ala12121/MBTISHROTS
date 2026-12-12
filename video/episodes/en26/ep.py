# 근거(research/entp_more_b.md en26): t1=1·2·3·4 ★★★ t2=5·6·7·8·9 ★★★ t3=10·11 ★★ t4=11·2 ★★ t5=t2·t4에서 나온 칭찬 펀치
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
TITLE = ('엔팁 여행 특', '계획은요?')
ENDNOTE = None
LINES = [
 ('t1', '[playful] 엔팁의 여행 계획은요, 숙소랑 맛집 하나 정하면 끝이에요.', '엔팁의 여행 계획은요,\n숙소랑 맛집 하나 정하면 끝이에요.'),
 ('t2', '[excited] 출발도 즉흥이에요. 퇴근하다가 "바다 보러 갈래?" 하고, 진짜 가요.', '출발도 즉흥이에요. 퇴근하다가\n"바다 보러 갈래?" 하고, 진짜 가요.'),
 ('t3', '[playful] 남들 다 가는 곳보다, 잘 안 알려진 곳에 더 끌려요.', '남들 다 가는 곳보다,\n잘 안 알려진 곳에 더 끌려요.'),
 ('t4', '[deadpan] 길도 잘 잃어요. 근데 헤매다 찾은 곳이 제일 좋았대요.', '길도 잘 잃어요.\n근데 헤매다 찾은 곳이 제일 좋았대요.'),
 ('t5', '[warm] 그래서 엔팁이랑 여행 가면, 계획표에 없던 추억이 꼭 하나 생겨요.', '그래서 엔팁이랑 여행 가면,\n계획표에 없던 추억이 꼭 하나 생겨요.'),
]
def pages(E):
    return {
     't1': beat(E, '여행 계획', '숙소 + 맛집 = 끝', 'entp_holding_up_a_smartphone', 'entp_n_b_travel_light', 0.45, rs=115),
     't2': beat(E, '퇴근길', '"바다 갈래?"', 'entp_tired_with_dark_circles', 'entp_n_b_beach', 0.4, rs=140),
     't3': beat(E, '유명한 곳 말고', '숨은 곳', 'entp_leaning_forward_with_big', 'entp_n_b_alley', 0.45),
     't4': beat(E, '길 잃음', '거기가 명소', 'entp_n_b_lost_map', 'entp_both_arms_raised_in', 0.4),
     't5': beat(E, '계획표엔 없던', '추억 하나', 'entp_n_b_travel_light', None, 0.45, two2=('entp_n_thumbsup', 'girl_waving_cheerfully_with_headphones')),
    }
