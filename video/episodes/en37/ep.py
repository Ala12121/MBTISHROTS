# 근거(research/entp_more_c.md en37): s1=1·2·3·4·5 ★★★ s2=1·3 ★★ s3=4·6·13 ★★ s4=8·9·10 ★★ s5=12 ★(~래요)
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
TITLE = ('학교 다닐 때', '엔팁')
ENDNOTE = None
LINES = [
 ('s1', '[playful] 시험 범위를 본 엔팁. "이 정도면, 삼 일이면 되겠는데?"', '시험 범위를 본 엔팁.\n"이 정도면, 3일이면 되겠는데?"'),
 ('s2', '[deadpan] 그리고 정확히 삼 일 전에 시작해서, 진짜 해내요. "거봐, 삼 일이면 된다니까."', '정확히 3일 전에 시작해서, 진짜 해내요.\n"거봐, 3일이면 된다니까."'),
 ('s3', '[playful] 수업 시간에는 질문 하나로, 선생님이랑 토론을 시작하고요.', '수업 시간에는 질문 하나로,\n선생님이랑 토론을 시작하고요.'),
 ('s4', '[cheerful] 쉬는 시간에는 개그 치러, 다른 교실까지 원정을 가요.', '쉬는 시간에는 개그 치러,\n다른 교실까지 원정을 가요.'),
 ('s5', '[playful] 그리고 존경하는 인물을 적는 칸엔, 꼭 엉뚱한 사람을 적었대요.', '그리고 존경하는 인물을 적는 칸엔,\n꼭 엉뚱한 사람을 적었대요.'),
]
def pages(E):
    return {
     's1': beat(E, '시험 범위', '"3일 컷"', 'entp_leaning_forward_with_big', 'entp_smug_know_it_all', 0.4),
     's2': beat(E, 'D-3 시작', '"거봐"', 'entp_n_c_cram', 'entp_both_arms_raised_in', 0.6),
     's3': beat(E, '질문 1개', '토론 시작', 'entp_n_c_hand_up', 'entp_n_debate', 0.5),
     's4': beat(E, '쉬는 시간', '옆 교실 원정', 'entp_dashing_forward_fast_with', 'entp_holding_the_belly_and', 0.5),
     's5': beat(E, '존경하는 인물:', '???', 'entp_n_c_form', 'entp_n_halo', 0.55),
    }
