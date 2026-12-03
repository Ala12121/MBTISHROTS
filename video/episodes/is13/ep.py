# 근거: w1=is13-1★★★(핫플보다 한적한 곳) w2=is13-2★★★(콕 집어 말하면 통함) w3=is13-3★★★(각자 폰 봐도 데이트) w4=is13-4★★(찾아와 놓고 내 반응만 봄) w5=is13-5★★(취소되면 속으로 살짝 신남)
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
TITLE = ('잇팁이랑', '데이트하면')
ENDNOTE = None
LINES = [
 ('w1', '[calm] 잇팁이랑 데이트하면요, 북적이는 곳보다 한적한 곳으로 가요.', '잇팁이랑 데이트하면요,\n북적이는 곳보다 한적한 곳으로 가요.'),
 ('w2', '[playful] "어디 특별한 데 가자"보다, "토요일에 그 집 가자"가 훨씬 잘 통해요.', '"어디 특별한 데 가자"보다,\n"토요일에 그 집 가자"가 훨씬 잘 통해요.'),
 ('w3', '[warm] 나란히 앉아서 각자 폰만 봐도요, 잇팁한텐 그게 데이트예요.', '나란히 앉아서 각자 폰만 봐도요,\n잇팁한텐 그게 데이트예요.'),
 ('w4', '[impressed] 코스는 열심히 찾아와 놓고 정작 자긴 시큰둥한데, 당신 반응만 보고 있는 거예요.', '코스는 열심히 찾아와 놓고 정작 자긴 시큰둥한데,\n당신 반응만 보고 있는 거예요.'),
 ('w5', '[playful] 근데 데이트가 취소되면요, 속으로 살짝 신나요. 그래도 당신 좋아하는 거 맞아요.', '근데 데이트가 취소되면요, 속으로 살짝 신나요.\n그래도 당신 좋아하는 거 맞아요.'),
]
def pages(E):
    return {
     'w1': beat(E, '북적이는 곳', '한적한 곳', 'istp_centered_turning_his_body', 'istp_walking_happily_and_lightly', 0.55),
     'w2': beat(E, '"특별한 데 가자"', '"토요일에 그 집"', 'istp_head_and_small_shoulders', 'istp_centered_giving_a_calm', 0.45, ts=110, rs=115),
     'w3': beat(E, '각자 폰 보기', '이것도 데이트', 'istp_centered_sitting_and_typing', 'istp_n_a_couch', 0.5),
     'w4': beat(E, '코스 열심히 찾음', '당신 반응만 봄', 'istp_holding_a_very_long', None, 0.55, ts=110, two2=('girl_excitedly_holding_up_two', 'istp_still_deadpan_flat_eyes')),
     'w5': beat(E, '데이트 취소', '속으로 살짝 신남', 'istp_holding_a_phone_to', 'istp_n_a_secret_yay', 0.35),
    }
