# 근거(research/istp_more_b.md is23): p1=1·2·3·4·5·7·8·9 ★★★ p2=4·2·14·5 ★★★ p3=10·11·12·13 ★★★ p4=1·5·6·7·15 ★★★ + 원상복구=7 ★(~대요) p5=p1 무음에서 나온 펀치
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
TITLE = ('잇팁 휴대폰 특', '이렇게 생겼어요')
ENDNOTE = None
LINES = [
 ('p1', '[calm] 잇팁의 휴대폰은 거의 항상 무음이에요. 진동도 아니고, 무음이요.', '잇팁의 휴대폰은 거의 항상 무음이에요.\n진동도 아니고, 무음이요.'),
 ('p2', '[playful] 그래서 연락은 생각날 때 한 번에 몰아서 보고, 답장도 몰아서 해요.', '그래서 연락은 생각날 때 몰아서 보고,\n답장도 몰아서 해요.'),
 ('p3', '[deadpan] 단톡방 알림은 꺼 둔 지 오래예요. 안 읽은 숫자가 몇백 개여도 평온해요.', '단톡방 알림은 꺼 둔 지 오래예요.\n안 읽은 숫자가 몇백 개여도 평온해요.'),
 ('p4', '[playful] 프로필 사진은 기본이거나 몇 년째 그대로예요. 몰래 바꿔 놨더니, 한 달 뒤에 되돌려 놨대요.', '프로필 사진은 기본이거나 몇 년째 그대로예요.\n몰래 바꿔 놨더니, 한 달 뒤에 되돌려 놨대요.'),
 ('p5', '[deadpan] 급하면 전화하라고요? 그것도 무음이에요.', '급하면 전화하라고요?\n그것도 무음이에요.'),
]
def pages(E):
    return {
     'p1': beat(E, '진동 말고', '무음', 'istp_holding_up_a_smartphone', 'istp_n_b_mute', 0.55, rs=150),
     'p2': beat(E, '연락은', '몰아서 확인', 'istp_holding_a_phone_overflowing', 'istp_holding_a_smartphone_typing', 0.5),
     'p3': beat(E, '단톡방 알림', '꺼 둔 지 오래', 'istp_holding_his_phone_sneaking', 'istp_sitting_cross_legged_calmly', 0.45),
     'p4': beat(E, '프사', '기본 or 몇 년째 그대로', 'istp_holding_a_phone_to', 'istp_n_b_default_profile', 0.4, rs=105),
     'p5': beat(E, '"급하면 전화해"', '그것도 무음', 'girl_holding_up_her_phone', 'istp_lying_face_down_flat', 0.55),
    }
