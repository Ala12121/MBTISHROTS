# 근거(research/entp_more_c.md en36): c1=1·2·3·4 ★★★ c2=1·2 ★★ c3=5·9 ★★(~대요) c4=5·1·6 ★★ c5=7·3·8 ★★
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
TITLE = ('엔팁이', '칭찬받으면')
ENDNOTE = None
LINES = [
 ('c1', '[playful] 엔팁은 칭찬을 정말 좋아해요. 근데 막상 칭찬해 주면, 고장이 나요.', '엔팁은 칭찬을 정말 좋아해요.\n근데 막상 칭찬해 주면, 고장이 나요.'),
 ('c2', '[playful] "아, 뭐… 사람이 원래 그렇지." 하면서, 괜히 딴 얘기로 돌리고요.', '"아, 뭐… 사람이 원래 그렇지." 하면서,\n괜히 딴 얘기로 돌리고요.'),
 ('c3', '[calm] "노력했네"보다, "타고났다"는 말을 더 좋아한대요.', '"노력했네"보다,\n"타고났다"는 말을 더 좋아한대요.'),
 ('c4', '[calm] 대신 빈말 칭찬은 귀신같이 알아채요. 진심일 때만 통해요.', '대신 빈말 칭찬은 귀신같이 알아채요.\n진심일 때만 통해요.'),
 ('c5', '[warm] 진심으로 칭찬받은 엔팁은요, 그날부터 더 잘해 주고 싶어서 안달이 나요.', '진심으로 칭찬받은 엔팁은요,\n그날부터 더 잘해 주고 싶어서 안달이 나요.'),
]
def pages(E):
    return {
     'c1': beat(E, '칭찬 좋아함', '근데 고장 남', 'entp_n_heart_eyes', 'entp_frozen_stiff_like_a', 0.5),
     'c2': beat(E, '"사람이 원래…"', '화제 전환 중', 'entp_standing_stiffly_eyes_glancing', 'entp_pink_blushing_cheeks_hands', 0.5),
     'c3': beat(E, '"노력했네"', '"타고났다"!', 'girl_n_istp_c_praise', 'entp_n_c_crown', 0.45),
     'c4': beat(E, '빈말 칭찬', '바로 들킴', 'girl_calmly_saying_a_one', 'entp_unimpressed_flat_face_half', 0.45),
     'c5': beat(E, '진심 칭찬 1번', '의욕 2배', 'entp_pink_blushing_cheeks_hands', 'entp_n_puppy', 0.45),
    }
