# 근거(research/istp_more_b.md is26): t1=1·2·3·4·5 ★★★ t2=7·8·9·10·3 ★★★ t3=3·4 ★★ t4=2·13 ★★('재밌다'는 2 한 곳 → ~대요) t5=4·11·12 ★★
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
TITLE = ('잇팁 여행 특', '계획은 큰 틀만')
ENDNOTE = None
LINES = [
 ('t1', '[playful] 잇팁의 여행 계획은 큰 틀만 잡아요. 나머지는 가서 생각해요.', '잇팁의 여행 계획은 큰 틀만 잡아요.\n나머지는 가서 생각해요.'),
 ('t2', '[calm] 혼자 여행도 잘 가요. 표 끊고 훌쩍 떠나요.', '혼자 여행도 잘 가요.\n표 끊고 훌쩍 떠나요.'),
 ('t3', '[calm] 유명한 관광지보다, 사람 없는 골목이랑 동네 밥집을 좋아해요.', '유명한 관광지보다, 사람 없는 골목이랑\n동네 밥집을 좋아해요.'),
 ('t4', '[impressed] 길이 꼬여도 당황을 안 해요. 오히려 수습하는 게 재밌대요.', '길이 꼬여도 당황을 안 해요.\n오히려 수습하는 게 재밌대요.'),
 ('t5', '[deadpan] 근데 갔다 와서 "어땠어?" 물어보면요, "좋았어." 끝이에요.', '근데 갔다 와서 "어땠어?" 물어보면요,\n"좋았어." 끝이에요.'),
]
def pages(E):
    return {
     't1': beat(E, '여행 계획', '나머진 가서 생각', 'istp_pointing_with_a_small', 'istp_n_b_travel_go', 0.45),
     't2': beat(E, '혼자 여행?', '훌쩍 떠남', 'istp_holding_a_phone_with', 'istp_walking_happily_and_lightly', 0.4),
     't3': beat(E, '관광지보다', '골목 · 동네 밥집', 'istp_annoyed_flat_squinting_eyes', 'istp_sitting_at_a_small', 0.45),
     't4': beat(E, '길이 꼬여도', '수습이 재밌음', 'istp_n_b_map_lost', 'istp_faint_satisfied_smile_eyes', 0.45),
     't5': beat(E, '"어땠어?"', '"좋았어." 끝', 'girl_centered_had_a_bright', 'istp_centered_giving_a_calm', 0.55),
    }
