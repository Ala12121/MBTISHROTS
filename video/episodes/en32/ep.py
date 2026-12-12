# 근거(research/entp_more_c.md en32): k1=2·3·4·5·6 ★★★ k2=1·4·2 ★★ k3=7·8·9·10 ★★★ k4=11 ★(~대요) k5=12·13 ★★(~래요로 부드럽게)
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
TITLE = ('단톡방 속', '엔팁 특')
ENDNOTE = None
LINES = [
 ('k1', '[playful] 조용하던 단톡방에, 엔팁이 한마디 던져요. "근데 그건 좀 아니지 않아?"', '조용하던 단톡방에, 엔팁이 한마디 던져요.\n"근데 그건 좀 아니지 않아?"'),
 ('k2', '[playful] 그 순간부터 불이 붙어요. 저녁 메뉴 하나 정하는 데도, 토론이 한 시간.', '그 순간부터 불이 붙어요.\n저녁 메뉴 하나 정하는 데도, 토론이 1시간.'),
 ('k3', '[playful] 반대로 단톡방이 며칠째 조용하면, 그건 또 못 참아요. 갑자기 나타나서 끝말잇기를 시작하죠.', '단톡방이 며칠째 조용하면, 그것도 못 참아요.\n갑자기 나타나서 끝말잇기 시작.'),
 ('k4', '[calm] 그러다 자기 말만 씹히면? 서운해하기 전에, 이유부터 분석한대요.', '그러다 자기 말만 씹히면?\n서운해하기 전에, 이유부터 분석한대요.'),
 ('k5', '[warm] 그리고 단톡방에서 유독 내 말에만 답이 빠르다면? 그게 엔팁식 애정 표현이래요.', '단톡방에서 유독 내 말에만 답이 빠르다면?\n그게 엔팁식 애정 표현이래요.'),
]
def pages(E):
    return {
     'k1': beat(E, '조용한 단톡방', ['"근데 그건', '아니지 않아?"'], 'entp_hunched_over_a_smartphone', 'entp_smug_know_it_all', 0.45, rs=115),
     'k2': beat(E, '메뉴 정하기', '토론 1시간째', 'entp_n_debate', 'entp_n_b_screenshots', 0.4),
     'k3': beat(E, '며칠째 조용…', '끝말잇기 시작!', 'entp_sitting_alone_on_the', 'entp_holding_up_a_smartphone', 0.5),
     'k4': beat(E, '내 말만 씹힘', '원인 분석 중', 'entp_frozen_stiff_like_a', 'entp_n_c_magnify', 0.45),
     'k5': beat(E, '내 말에만 칼답', '= 애정 표현', 'girl_holding_up_her_phone', 'entp_pink_blushing_cheeks_hands', 0.55),
    }
