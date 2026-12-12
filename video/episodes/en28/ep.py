# 근거(research/entp_more_b.md en28): w1=1·2·3 ★★ w2=4·1·5·6 ★★★ w3=1·4 ★★ w4=7·8 ★★ w5=w2에서 나온 칭찬 펀치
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
TITLE = ('엔팁 주말 특', '"지금 나올래?"')
ENDNOTE = None
LINES = [
 ('w1', '[playful] 엔팁 주말 계획이요? 딱히 없어요. 그게 계획이에요.', '엔팁 주말 계획이요?\n딱히 없어요. 그게 계획이에요.'),
 ('w2', '[cheerful] 대신 당일에 연락이 와요. "지금 나올래?"', '대신 당일에 연락이 와요.\n"지금 나올래?"'),
 ('w3', '[calm] 몇 주 전에 잡은 약속은, 날짜가 다가올수록 은근 부담스럽대요.', '몇 주 전에 잡은 약속은,\n날짜가 다가올수록 은근 부담스럽대요.'),
 ('w4', '[deadpan] 그러다 아무도 안 만난 주말엔, 혼자 고민해요. "나 외향인 맞나?"', '그러다 아무도 안 만난 주말엔, 혼자 고민해요.\n"나 외향인 맞나?"'),
 ('w5', '[warm] 그러니까 엔팁의 "지금 나올래?"는, 지금 네가 보고 싶다는 뜻이에요.', '그러니까 엔팁의 "지금 나올래?"는,\n지금 네가 보고 싶다는 뜻이에요.'),
]
def pages(E):
    return {
     'w1': beat(E, '주말 계획', '없음이 계획', 'entp_lying_limp_and_sprawled', 'entp_n_thumbsup', 0.45),
     'w2': beat(E, '당일에', '"지금 나올래?"', 'entp_holding_a_phone_to', 'entp_dashing_forward_fast_with', 0.4, rs=140),
     'w3': beat(E, '몇 주 전 약속', '은근 부담', 'entp_holding_a_smartphone_right', 'entp_standing_stiffly_eyes_glancing', 0.45),
     'w4': beat(E, '아무도 안 만난 주말', '"나 외향인 맞나?"', 'entp_sitting_alone_on_the', 'entp_leaning_forward_with_big', 0.55, ts=105, rs=115),
     'w5': beat(E, '"지금 나올래?"', '보고 싶다는 뜻', 'girl_looking_at_her_phone', 'entp_pink_blushing_cheeks_hands', 0.5),
    }
