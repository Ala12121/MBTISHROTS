# 근거(research/istp_more_b.md is30): c1=1·2·3·4·5·8 ★★★ c2=1·7·8 ★★ c3=4·10·11 ★★ c4=3·4·12 ★★ c5=13·14·15·16·17 ★★★ (칭찬형)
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
TITLE = ('잇팁이 의외로', '잘하는 것')
ENDNOTE = None
LINES = [
 ('c1', '[impressed] 고장 난 건 일단 뜯어 봐요. 그리고 웬만하면 고쳐 놔요.', '고장 난 건 일단 뜯어 봐요.\n그리고 웬만하면 고쳐 놔요.'),
 ('c2', '[impressed] 조립도 설명서 없이 뚝딱이에요. 처음 보는 기계도 금방 다뤄요.', '조립도 설명서 없이 뚝딱이에요.\n처음 보는 기계도 금방 다뤄요.'),
 ('c3', '[warm] 일도 의외로 꼼꼼해요. 대충 하는 것 같은데, 결과물을 보면 빈틈이 없어요.', '일도 의외로 꼼꼼해요. 대충 하는 것 같은데,\n결과물을 보면 빈틈이 없어요.'),
 ('c4', '[playful] 게임도 이상하게 잘해요. 조용히 하다가 혼자 이기고 있어요.', '게임도 이상하게 잘해요.\n조용히 하다가 혼자 이기고 있어요.'),
 ('c5', '[warm] 그리고 비밀 얘기는 잇팁한테 하세요. 입이 무겁다기보다, 남 얘기를 옮길 생각 자체가 없어요.', '그리고 비밀 얘기는 잇팁한테 하세요. 입이 무겁다기보다,\n남 얘기를 옮길 생각 자체가 없어요.'),
]
def pages(E):
    return {
     'c1': beat(E, '고장 나면', '일단 뜯어서 고침', 'istp_holding_a_strange_decorative', 'istp_sitting_and_fixing_a', 0.4),
     'c2': beat(E, '조립', '설명서 없이 뚝딱', 'istp_n_b_assemble', 'istp_chest_puffed_out_proudly', 0.45),
     'c3': beat(E, '대충 하는 것 같은데', '결과물은 빈틈없음', 'istp_sitting_and_typing_on', 'girl_centered_hands_clasped_near', 0.5, ts=105, rs=110),
     'c4': beat(E, '게임도', '혼자 이기는 중', 'istp_n_b_gamepad', 'istp_jumping_excitedly_with_both', 0.45),
     'c5': beat(E, '비밀 얘기는', '잇팁한테', 'girl_cupping_one_hand_beside', 'istp_waving_one_hand_dismissively', 0.4),
    }
