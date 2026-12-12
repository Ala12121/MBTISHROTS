# 근거(research/entp_more_c.md en33): h1=1·2·3·4 ★★★ h2=5·6·7·10 ★★★ h3=4·3 ★★ h4=3 ★(~래요) h5=8·1·9 ★★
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
TITLE = ('모임 자리의', '엔팁')
ENDNOTE = None
LINES = [
 ('h1', '[deadpan] 모임 전날 엔팁은 "아, 귀찮은데 가지 말까?" 해요. 근데 막상 가면, 막차까지 있어요.', '모임 전날엔 "아, 귀찮은데 가지 말까?"\n근데 막상 가면, 막차까지 있어요.'),
 ('h2', '[cheerful] 대화가 끊겨서 다들 폰만 볼 때, 정적을 깨는 것도 엔팁이에요.', '대화가 끊겨서 다들 폰만 볼 때,\n정적을 깨는 것도 엔팁이에요.'),
 ('h3', '[playful] 1차가 끝나기도 전에, "2차 어디 갈래?"를 제일 먼저 묻고요.', '1차가 끝나기도 전에,\n"2차 어디 갈래?"를 제일 먼저 묻고요.'),
 ('h4', '[playful] 엔팁끼리 모였더니, 2차 장소를 못 정해서 1차에서 새벽까지 있었대요.', '엔팁끼리 모였더니, 2차 장소를 못 정해서\n1차에서 새벽까지 있었대요.'),
 ('h5', '[deadpan] 그리고 다음 날은 완전 방전. 하루 종일 집 밖으로 안 나와요.', '그리고 다음 날은 완전 방전.\n하루 종일 집 밖으로 안 나와요.'),
]
def pages(E):
    return {
     'h1': beat(E, '전날: 갈까 말까', '당일: 막차까지', 'entp_unimpressed_flat_face_half', 'entp_wearing_a_cone_party', 0.5, ts=110, rs=120),
     'h2': beat(E, '정적…', '엔팁 출동', 'girl_looking_at_her_phone', 'entp_n_mic', 0.5),
     'h3': beat(E, '1차 진행 중', '"2차 어디?"', 'entp_sitting_cross_legged_eating', 'entp_n_c_cheers', 0.4),
     'h4': beat(E, '2차 장소 회의', '결국 1차에서 새벽', 'entp_n_debate', 'entp_tired_with_dark_circles', 0.5, rs=110),
     'h5': beat(E, '다음 날', '배터리 0%', 'entp_n_b_low_battery', 'entp_lying_limp_and_sprawled', 0.4),
    }
