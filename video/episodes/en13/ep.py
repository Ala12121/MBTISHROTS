# 근거(research/entp_more_a.md): d1=en13-1★★★(뻔한 코스 지루, 새로운 곳) d2=en13-2★★(가다가 꽂히면 즉흥 변경) d3=en13-3★(영화 끝나자마자 분석→"~래요") d4=en13-4★★★(몇 시간 대화해도 할 말 남음) d5=en13-5★★(즉흥 엔팁이 코스를 짜 왔다면 공들인 것)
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
TITLE = ('엔팁이랑', '데이트하면')
ENDNOTE = None
LINES = [
 ('d1', '[playful] 엔팁이랑 데이트하면, 뻔한 코스는 오래 못 가요. "여기 새로 생겼대!"가 입버릇이거든요.', '엔팁이랑 데이트하면, 뻔한 코스는 오래 못 가요.\n"여기 새로 생겼대!"가 입버릇이거든요.'),
 ('d2', '[cheerful] 가는 길에 뭐가 꽂히면, 코스가 그 자리에서 바뀌어요.', '가는 길에 뭐가 꽂히면,\n코스가 그 자리에서 바뀌어요.'),
 ('d3', '[deadpan] 영화를 보면, 끝나자마자 분석이 시작된대요. "근데 그 장면 말이 돼?"', '영화를 보면, 끝나자마자 분석이 시작된대요.\n"근데 그 장면 말이 돼?"'),
 ('d4', '[warm] 그래도 제일 좋은 건 대화예요. 몇 시간을 떠들어도, 할 말이 안 떨어져요.', '그래도 제일 좋은 건 대화예요.\n몇 시간을 떠들어도, 할 말이 안 떨어져요.'),
 ('d5', '[surprised] 그런 엔팁이 데이트 코스를 미리 짜 왔다면? 그날은 진짜 공들인 거예요.', '그런 엔팁이 데이트 코스를 미리 짜 왔다면?\n그날은 진짜 공들인 거예요.'),
]
def pages(E):
    return {
     'd1': beat(E, '밥 → 카페 → 영화', '"새로 생겼대!"', 'entp_unimpressed_flat_face_half', 'entp_dashing_forward_fast_with', 0.45, ts=110),
     'd2': beat(E, '가다가 꽂히면', '코스 즉석 변경', 'girl_waving_cheerfully_with_headphones', 'entp_innocent_bright_clueless_smile', 0.45),
     'd3': beat(E, '영화 끝나자마자', '"근데 그 장면…"', 'entp_sitting_cross_legged_eating', 'entp_n_explain', 0.4),
     'd4': beat(E, '제일 좋은 데이트', '대화 몇 시간째', 'entp_n_trivia', None, 0.4, two2=('entp_n_mic', 'girl_n_enfp_laugh')),
     'd5': beat(E, '즉흥 엔팁이', '코스를 짜 왔다?', 'entp_leaning_back_relaxed_holding', 'entp_n_a_map', 0.45),
    }
