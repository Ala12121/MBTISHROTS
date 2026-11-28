# 근거: a1=859(원래 화를 잘 안 냄) a2=863(큰소리 대신 이유를 설명함) a3=880(소용없으면 입 다묾 → 조용해지면 진짜 화남) a4=863(담백한 사과 + 같은 실수 안 하기) a5=878(한 번은 잡고, 안 잡히면 끝)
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
TITLE = ('잇팁이 화났을 때', '알아 두면 좋은 것')
ENDNOTE = None
LINES = [
 ('a1', '[calm] 잇팁은 원래 화를 잘 안 내요. 웬만한 건 "그럴 수 있지" 하고 넘어가요.', '잇팁은 원래 화를 잘 안 내요.\n웬만한 건 "그럴 수 있지" 하고 넘어가요.'),
 ('a2', '[serious] 화가 나도 소리를 지르진 않아요. 뭐가 문제였는지 이유를 설명해요.', '화가 나도 소리를 지르진 않아요.\n뭐가 문제였는지 이유를 설명해요.'),
 ('a3', '[serious] 근데 갑자기 조용해졌다? 말해 봐야 소용없다고 느낀 거예요. 그게 진짜 화난 거예요.', '근데 갑자기 조용해졌다? 말해 봐야 소용없다고\n느낀 거예요. 그게 진짜 화난 거예요.'),
 ('a4', '[warm] 그럴 땐 길게 변명하지 말고, 담백하게 사과하고 같은 실수만 안 하면 돼요.', '그럴 땐 길게 변명하지 말고, 담백하게 사과하고\n같은 실수만 안 하면 돼요.'),
 ('a5', '[playful] 잇팁은 딱 한 번은 잡아요. 근데 그때 안 잡히면, 미련 없이 끝이에요.', '잇팁은 딱 한 번은 잡아요.\n근데 그때 안 잡히면, 미련 없이 끝이에요.'),
]
def pages(E):
    return {
     'a1': beat(E, '웬만한 일', '"그럴 수 있지"', 'istp_sitting_cross_legged_calmly', 'istp_centered_giving_a_calm', 0.5),
     'a2': beat(E, '큰소리 X', '이유를 설명함', 'istp_crossing_both_arms_in', 'istp_pointing_with_a_small', 0.45),
     'a3': beat(E, '갑자기 조용', '진짜 화난 것', 'istp_standing_staring_blankly_into', 'istp_annoyed_flat_squinting_eyes', 0.6),
     'a4': beat(E, '긴 변명 X', '사과 + 같은 실수 X', 'girl_surrounded_by_scribbled_spiral', 'girl_bowing_slightly_with_an', 0.4, rs=110),
     'a5': beat(E, '한 번은 잡음', '두 번은 없음', 'istp_one_arm_stretched_out', 'istp_seen_from_the_side', 0.5),
    }
