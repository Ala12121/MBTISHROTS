# 근거: v1=is12-1★★★(좋아해도 평소랑 똑같이 대함) v2=is12-2★★★(고쳐 주는 건 누구한테나) v3=is12-3★★★(선톡X·답장 빠름=좋은 신호) v4=is12-4★★★(싫은 사람은 아예 안 만남) v5=is12-5★(잇팁 기준 펄펄=남들 눈엔 미지근→"~래요")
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
TITLE = ('잇팁 썸,', '헷갈릴 때')
ENDNOTE = None
LINES = [
 ('v1', '[playful] 잇팁 썸이 헷갈리는 이유요? 좋아해도 평소랑 거의 똑같이 대하거든요.', '잇팁 썸이 헷갈리는 이유요?\n좋아해도 평소랑 거의 똑같이 대하거든요.'),
 ('v2', '[calm] 고장 난 걸 고쳐 줬다고요? 그건 누구한테나 해 줘요. 그것만으론 몰라요.', '고장 난 걸 고쳐 줬다고요? 그건 누구한테나\n해 줘요. 그것만으론 몰라요.'),
 ('v3', '[impressed] 대신 선톡은 안 하는데 답장은 바로 온다? 그건 꽤 좋은 신호예요.', '대신 선톡은 안 하는데 답장은 바로 온다?\n그건 꽤 좋은 신호예요.'),
 ('v4', '[serious] 진짜 기준은 이거예요. 싫은 사람은 아예 안 만나요. 계속 만나 준다면, 그게 답이에요.', '진짜 기준은 이거예요. 싫은 사람은 아예 안 만나요.\n계속 만나 준다면, 그게 답이에요.'),
 ('v5', '[warm] 잇팁 기준으론 펄펄 끓는 마음이, 남들 눈엔 미지근해 보일 뿐이래요.', '잇팁 기준으론 펄펄 끓는 마음이,\n남들 눈엔 미지근해 보일 뿐이래요.'),
]
def pages(E):
    return {
     'v1': beat(E, '좋아해도', '평소랑 똑같음', 'istp_facing_front_deadpan_two', 'girl_head_tilted_to_the', 0.55),
     'v2': beat(E, '고쳐 줬다?', '누구한테나 해 줌', 'istp_sitting_and_fixing_a', 'istp_centered_shrugging_with_both', 0.5),
     'v3': beat(E, '선톡 X, 답장 칼같이', '꽤 좋은 신호', 'istp_holding_a_smartphone_typing', 'girl_looking_at_her_phone', 0.55, ts=105),
     'v4': beat(E, '싫은 사람은', ['아예 안 만남', '계속 만나 준다 = 답'], 'istp_crossing_both_arms_in', 'istp_giving_a_small_polite', 0.45, rs=110),
     'v5': beat(E, '잇팁 기준: 펄펄', '남들 눈엔 미지근', 'istp_n_a_thermo', 'girl_holding_a_big_magnifying', 0.5),
    }
