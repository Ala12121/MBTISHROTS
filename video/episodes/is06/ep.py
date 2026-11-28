# 근거: l1=804(연애해도 SNS 티 안 냄) l2=1012(좋아하는 사람한텐 어리광) l3=I26(데려다주기) l4=I22·603(혼자 쉬던 시간을 너한테 씀) l5=1017("보고 싶다" 잘 안 함, 몇 년 만에 봐도 똑같이 대함 — 의견 갈림 → "~대요"+엔딩 표기)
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
TITLE = ('잇팁이랑 사귀면', '생기는 일')
ENDNOTE = '(이건 잇팁끼리도 갈린대요)'
LINES = [
 ('l1', '[playful] 잇팁이랑 사귀어도 SNS엔 아무 티가 안 나요. 주변에선 다들 솔로인 줄 알아요.', '잇팁이랑 사귀어도 SNS엔 아무 티가 안 나요.\n주변에선 다들 솔로인 줄 알아요.'),
 ('l2', '[surprised] 근데 둘만 있으면 어리광을 부려요. 네, 그 잇팁이요.', '근데 둘만 있으면 어리광을 부려요.\n네, 그 잇팁이요.'),
 ('l3', '[warm] 데이트 끝나면 "조심히 가" 대신, 그냥 집 앞까지 같이 걸어가 줘요.', '데이트 끝나면 "조심히 가" 대신,\n그냥 집 앞까지 같이 걸어가 줘요.'),
 ('l4', '[warm] 혼자 쉬는 시간이 제일 소중한 사람이, 그 시간을 당신한테 쓰는 거예요.', '혼자 쉬는 시간이 제일 소중한 사람이,\n그 시간을 당신한테 쓰는 거예요.'),
 ('l5', '[calm] "보고 싶어"는 잘 안 하는데, 몇 년 만에 봐도 어제 본 것처럼 대한대요.', '"보고 싶어"는 잘 안 하는데,\n몇 년 만에 봐도 어제 본 것처럼 대한대요.'),
]
def pages(E):
    return {
     'l1': beat(E, 'SNS: 조용', '다들 솔로인 줄', 'istp_sitting_and_typing_on', 'istp_looking_away_and_whistling', 0.5),
     'l2': beat(E, '밖: 무표정', '둘이: 어리광', 'istp_facing_front_deadpan_two', 'istp_n_clingy', 0.35),
     'l3': beat(E, '"조심히 가"', '집 앞까지 같이', 'girl_waving_cheerfully_with_headphones', None, 0.45,
                two2=('girl_waving_cheerfully_with_headphones', 'istp_walking_forward_obediently_with')),
     'l4': beat(E, '혼자 쉬는 시간', '당신한테 씀', 'istp_lying_down_comfortably_on', 'istp_holding_a_big_heart', 0.55),
     'l5': beat(E, '"보고 싶어"는 드묾', '몇 년 만에도 그대로', 'istp_standing_centered_hands_in', 'istp_giving_a_small_polite', 0.45, ts=105, rs=110),
    }
