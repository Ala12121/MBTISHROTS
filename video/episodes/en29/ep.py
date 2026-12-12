# 근거(research/entp_more_b.md en29): m1=1·2 ★★ m2=4·1·5·6 ★★★ m3=7 ★(~대요) m4=8 ★(~대요) m5=m1·m4에서 나온 펀치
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
TITLE = ('엔팁 돈 쓰는 법', '어디에 쓰냐면')
ENDNOTE = None
LINES = [
 ('m1', '[playful] 엔팁은 물건보다 경험에 돈을 써요. 처음 해 보는 거라면 더 그렇고요.', '엔팁은 물건보다 경험에 돈을 써요.\n처음 해 보는 거라면 더 그렇고요.'),
 ('m2', '[cheerful] 친구들이랑 놀 때는 지갑이 잘 열려요. "오늘은 내가 살게!"', '친구들이랑 놀 때는 지갑이 잘 열려요.\n"오늘은 내가 살게!"'),
 ('m3', '[deadpan] 가계부 앱도 깔아 봤대요. 며칠 써 보고, "생각보다 별로네" 했대요.', '가계부 앱도 깔아 봤대요.\n며칠 써 보고, "생각보다 별로네" 했대요.'),
 ('m4', '[calm] 그러다 문득 통장 잔액을 보고, 조용히 반성한대요. 아주 잠깐요.', '그러다 문득 통장 잔액을 보고,\n조용히 반성한대요. 아주 잠깐요.'),
 ('m5', '[playful] 그러니 엔팁한테 "그거 왜 샀어?"는 묻지 마세요. 썰이 세 개쯤 준비돼 있거든요.', '그러니 엔팁한테 "그거 왜 샀어?"는 묻지 마세요.\n썰이 세 개쯤 준비돼 있거든요.'),
]
def pages(E):
    return {
     'm1': beat(E, '물건보다', '경험에 씀', 'entp_holding_a_small_plain', 'entp_n_b_ticket', 0.4),
     'm2': beat(E, '친구랑 놀 땐', '"내가 살게!"', 'entp_n_speaker', 'entp_n_b_treat', 0.45, rs=140),
     'm3': beat(E, '가계부 앱', '며칠 만에 끝', 'entp_n_spreadsheet', 'entp_unimpressed_flat_face_half', 0.45),
     'm4': beat(E, '잔고 확인', '잠깐 반성', 'entp_holding_up_a_smartphone', 'entp_lips_pressed_tightly_shut', 0.4),
     'm5': beat(E, '"그거 왜 샀어?"', '썰 3개 준비됨', 'girl_head_tilted_to_the', 'entp_n_trivia', 0.5),
    }
