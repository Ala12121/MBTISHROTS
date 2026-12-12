# 근거(research/entp_more_b.md en23): p1=1 ★(~래요) p2=2·3·4 ★★ p3=5·6 ★★ p4=7·8·9 ★★ p5=10 ★(~대요, 반대 의견 11 있어 '친구 말로는')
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
TITLE = ('엔팁 휴대폰 특', '열어 보면')
ENDNOTE = None
LINES = [
 ('p1', '[playful] 엔팁 휴대폰 배터리는, 늘 이십 퍼센트대래요.', '엔팁 휴대폰 배터리는,\n늘 20%대래요.'),
 ('p2', '[deadpan] 사진첩은 캡처랑 저장한 짤로 꽉 차 있어요. 정리는 날 잡고 한 번에 해요.', '사진첩은 캡처랑 저장한 짤로 꽉 차 있어요.\n정리는 날 잡고 한 번에 해요.'),
 ('p3', '[playful] 폰 케이스랑 배경화면도 자주 바뀌어요. 직접 칠해서 만든 케이스도 금방 질렸대요.', '폰 케이스랑 배경화면도 자주 바뀌어요.\n직접 칠해서 만든 케이스도 금방 질렸대요.'),
 ('p4', '[deadpan] 자기 전에 커뮤니티 잠깐 들어갔다가, 댓글로 토론하다 보면 한 시간이 가요.', '자기 전에 커뮤니티 잠깐 들어갔다가,\n댓글로 토론하다 보면 한 시간이 가요.'),
 ('p5', '[warm] 근데 친구 말로는, 만나서 놀 땐 폰을 거의 안 본대요. 눈앞의 사람이 더 재밌거든요.', '근데 친구 말로는, 만나서 놀 땐 폰을 거의 안 본대요.\n눈앞의 사람이 더 재밌거든요.'),
]
def pages(E):
    return {
     'p1': beat(E, '배터리', '늘 20%대', 'entp_holding_up_a_smartphone', 'entp_n_b_low_battery', 0.4, rs=150),
     'p2': beat(E, '사진첩', '캡처 가득', 'entp_hunched_over_a_smartphone', 'entp_n_b_screenshots', 0.4),
     'p3': beat(E, '폰 케이스', '또 바뀜', 'entp_holding_a_smartphone_right', 'entp_n_b_paint_case', 0.4),
     'p4': beat(E, '자기 전 잠깐', '댓글 토론 1시간', 'entp_n_night_search', 'entp_n_debate', 0.45, rs=115),
     'p5': beat(E, '친구 만나면', '폰은 주머니에', 'entp_holding_a_phone_to', None, 0.4, two2=('entp_n_trivia', 'girl_n_entp_amazed')),
    }
