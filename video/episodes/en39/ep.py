# 근거(research/entp_more_c.md en39): l1=1·2·3·4 ★★★ l2=2 ★(~대요) l3=5·6·7 ★★ l4=6·8·9·5 ★★★ l5=5·6 ★★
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
TITLE = ('엔팁이', '팀장이 되면')
ENDNOTE = None
LINES = [
 ('l1', '[playful] 엔팁 팀장의 회의는요, 안건 하나를 넣으면 아이디어가 다섯 개 나와요.', '엔팁 팀장의 회의는요,\n안건 하나를 넣으면 아이디어가 다섯 개.'),
 ('l2', '[deadpan] 아침에 A안으로 정했는데, 점심 먹고 오면 "근데 B안도 괜찮지 않아?" 한대요.', '아침에 A안으로 정했는데, 점심 먹고 오면\n"근데 B안도 괜찮지 않아?" 한대요.'),
 ('l3', '[calm] 대신 자잘한 보고는 안 받아요. "알아서 해 봐요. 결과만 알려 주고."', '대신 자잘한 보고는 안 받아요.\n"알아서 해 봐요. 결과만 알려 주고."'),
 ('l4', '[serious] 위에서 이상한 지시가 내려오면? 팀원 대신, 엔팁이 따지러 가요.', '위에서 이상한 지시가 내려오면?\n팀원 대신, 엔팁이 따지러 가요.'),
 ('l5', '[warm] 정작 본인은 팀장 하기 싫다면서요. 팀원들은 그 팀장 밑이, 제일 편하대요.', '정작 본인은 팀장 하기 싫다면서요.\n팀원들은 그 팀장 밑이, 제일 편하대요.'),
]
def pages(E):
    return {
     'l1': beat(E, '안건: 1개', '아이디어: 5개', 'entp_n_c_boss', 'entp_n_explain', 0.45),
     'l2': beat(E, '오전: A안', '오후: "B안은?"', 'entp_n_c_boss', 'entp_n_debate', 0.45),
     'l3': beat(E, '보고: 결과만', '과정: 자유', 'entp_n_c_boss', 'entp_n_thumbsup', 0.5),
     'l4': beat(E, '이상한 지시', '엔팁이 막음', 'girl_surrounded_by_scribbled_spiral', 'entp_stepping_forward_boldly_with', 0.45),
     'l5': beat(E, '본인: 하기 싫음', '팀원: 제일 편함', 'entp_lying_limp_and_sprawled', None, 0.5, two2=('girl_n_enfp_thumbsup', 'entp_pink_blushing_cheeks_hands')),
    }
