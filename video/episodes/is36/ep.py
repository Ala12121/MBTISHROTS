# 근거(research/istp_more_c.md is36): p1=①②③ ★★ p2=②③ ★★ p3=② ★(~래요) p4=④⑤ ★★ p5=③ ★(~대요)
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
TITLE = ('잇팁이', '칭찬받으면')
ENDNOTE = None
LINES = [
 ('p1', '[playful] 잇팁한테 칭찬을 하면, "그래? 별것도 아닌데." 하고 바로 끝나요.', '잇팁한테 칭찬을 하면,\n"그래? 별것도 아닌데." 하고 바로 끝나요.'),
 ('p2', '[deadpan] 그러고는 괜히 딴 데를 보거나, 물 마시러 자리를 떠요.', '그러고는 괜히 딴 데를 보거나,\n물 마시러 자리를 떠요.'),
 ('p3', '[playful] 옆에서 "좋은가 보다?" 하면, 단호하게 "아닌데?"래요.', '옆에서 "좋은가 보다?" 하면,\n단호하게 "아닌데?"래요.'),
 ('p4', '[calm] 막연한 "최고야"보다는, 어디가 좋았는지 말해 줘야 믿어요.', '막연한 "최고야"보다는,\n어디가 좋았는지 말해 줘야 믿어요.'),
 ('p5', '[playful] 그리고 칭찬받은 그 옷이요? 아무렇지 않은 척, 다음에 또 입고 나온대요.', '그리고 칭찬받은 그 옷이요?\n아무렇지 않은 척, 다음에 또 입고 나온대요.'),
]
def pages(E):
    return {
     'p1': beat(E, '칭찬', '"별것도 아닌데"', 'girl_n_istp_c_praise', 'istp_centered_giving_a_calm', 0.45),
     'p2': beat(E, '그다음', '괜히 자리 뜸', 'istp_n_c_shy_away', 'istp_seen_from_the_side', 0.5),
     'p3': beat(E, '"좋은가 보다?"', '"아닌데?"', 'girl_cupping_one_hand_beside', 'istp_annoyed_flat_squinting_eyes', 0.5, ts=110),
     'p4': beat(E, '"최고야" △', '"이 부분 좋다" ○', 'istp_centered_shrugging_with_both', 'istp_faint_satisfied_smile_eyes', 0.45, rs=115),
     'p5': beat(E, '칭찬받은 옷', '또 입고 옴', 'istp_looking_away_and_whistling', 'istp_n_c_collar', 0.45),
    }
