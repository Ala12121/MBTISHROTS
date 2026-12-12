# 근거(research/entp_more_c.md en34): m1=1·2·3·4 ★★★ m2=1 ★(~래요) m3=6·7·8 ★★ m4=4·5·9·10 ★★★ m5=12·13·14·7 ★★★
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
TITLE = ('처음 보는 사람', '앞의 엔팁')
ENDNOTE = None
LINES = [
 ('m1', '[playful] 엔팁은 처음 보는 사람한테도, 질문을 쉬지 않고 해요. 거의 호구조사 수준이에요.', '엔팁은 처음 보는 사람한테도, 질문을 쉬지 않아요.\n거의 호구조사 수준이에요.'),
 ('m2', '[warm] 근데 그 질문, 상대가 어색할까 봐 계속 던지는 거래요.', '근데 그 질문,\n상대가 어색할까 봐 계속 던지는 거래요.'),
 ('m3', '[playful] 처음 본 날 말을 놓는 것도 흔해요. 두 번째 만나면, 오랜 친구처럼 굴고요.', '처음 본 날 말을 놓는 것도 흔해요.\n두 번째 만나면, 오랜 친구처럼 굴고요.'),
 ('m4', '[calm] 대신 말은 많아도, 속마음은 쉽게 안 꺼내요.', '대신 말은 많아도,\n속마음은 쉽게 안 꺼내요.'),
 ('m5', '[cheerful] 진짜 친해지는 순간은 따로 있어요. 엔팁의 드립을, 한 번에 받아쳤을 때요.', '진짜 친해지는 순간은 따로 있어요.\n엔팁의 드립을, 한 번에 받아쳤을 때요.'),
]
def pages(E):
    return {
     'm1': beat(E, '처음 본 사이', '질문 폭격', None, None, 0.45, two1=('entp_leaning_forward_with_big', 'girl_head_tilted_to_the'), two2=('entp_n_trivia', 'girl_n_istp_c_nervous')),
     'm2': beat(E, '사실은…', '어색할까 봐', 'entp_n_a_check', 'entp_innocent_bright_clueless_smile', 0.4),
     'm3': beat(E, '첫날: 말 놓음', '둘째 날: 절친 모드', 'entp_n_b_new_place', 'entp_holding_the_belly_and', 0.5, rs=115),
     'm4': beat(E, '말: 많음', '속마음: 비공개', 'entp_n_trivia', 'entp_lips_pressed_tightly_shut', 0.45),
     'm5': beat(E, '드립 받아침', '= 친구 확정', 'girl_n_enfp_laugh', 'entp_both_arms_raised_in', 0.55),
    }
