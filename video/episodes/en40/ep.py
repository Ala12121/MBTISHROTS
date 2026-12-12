# 근거(research/entp_more_c.md en40): x1=1·2·3·4 ★★★ x2=5·2·6·1 ★★★ x3=4·7·3 ★★ x4=3·8·2 ★★ x5=8·3 ★★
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
TITLE = ('엔팁이', '스트레스 받으면')
ENDNOTE = None
LINES = [
 ('x1', '[calm] 엔팁이 스트레스를 받으면, 제일 먼저 말이 줄어요. 시끄럽던 사람이 조용해지죠.', '엔팁이 스트레스를 받으면, 제일 먼저 말이 줄어요.\n시끄럽던 사람이 조용해지죠.'),
 ('x2', '[playful] "무슨 일 있어?" 하고 물어보면, "응? 아냐, 나 괜찮아."', '"무슨 일 있어?" 하고 물어보면,\n"응? 아냐, 나 괜찮아."'),
 ('x3', '[playful] 그러다 갑자기 안 하던 걸 시작해요. 새벽 산책, 즉흥 여행, 새 취미까지.', '그러다 갑자기 안 하던 걸 시작해요.\n새벽 산책, 즉흥 여행, 새 취미까지.'),
 ('x4', '[calm] 아니면 음악을 크게 틀어 놓고, 혼자 머릿속을 정리해요.', '아니면 음악을 크게 틀어 놓고,\n혼자 머릿속을 정리해요.'),
 ('x5', '[cheerful] 대신 회복은 빨라요. 다음 날 아무 일 없었다는 듯, 단톡방에 드립 치면서 돌아와요.', '대신 회복은 빨라요. 다음 날 아무 일 없었다는 듯,\n단톡방에 드립 치면서 돌아와요.'),
]
def pages(E):
    return {
     'x1': beat(E, '평소: 수다', '지금: 조용', 'entp_n_trivia', 'entp_lips_pressed_tightly_shut', 0.5),
     'x2': beat(E, '"무슨 일 있어?"', '"아냐, 괜찮아"', 'girl_head_tilted_to_the', 'entp_forced_wide_smile_with', 0.45),
     'x3': beat(E, '갑자기', '새 취미 시작', 'entp_sitting_alone_on_the', 'entp_n_b_try_all', 0.4),
     'x4': beat(E, '음악 크게', '정리 중', 'entp_n_c_headphones', 'entp_humming_happily_with_music', 0.5),
     'x5': beat(E, '다음 날', '복귀 완료', 'entp_holding_up_a_smartphone', 'entp_innocent_bright_clueless_smile', 0.35),
    }
