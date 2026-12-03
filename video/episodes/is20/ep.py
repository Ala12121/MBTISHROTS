# 근거: h1=is20-1★★★(애인 앞 초딩 장난, 괴롭히는 게 애정 표현) h2=is20-2★★(생선 살 발라 주고 입가 닦아 줌) h3=is20-3★★(맨날 예쁘다고 함) h4=is20-4★(애인 징징은 받아 줌→"~대요") h5=is20-5★(본인도 이럴 줄 몰랐대→"~대요"). is06 어리광·혼자 시간과 안 겹치게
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
TITLE = ('애인한테만', '보이는 잇팁')
ENDNOTE = None
LINES = [
 ('h1', '[playful] 애인 앞에서 잇팁은 초등학생이 돼요. 툭툭 건드리고 놀리는 게 애정 표현이거든요.', '애인 앞에서 잇팁은 초등학생이 돼요.\n툭툭 건드리고 놀리는 게 애정 표현이거든요.'),
 ('h2', '[warm] 밥 먹을 땐 생선 살을 다 발라서 앞에 놔 주고, 입가도 닦아 줘요.', '밥 먹을 땐 생선 살을 다 발라서\n앞에 놔 주고, 입가도 닦아 줘요.'),
 ('h3', '[surprised] 그리고 맨날 예쁘다고 해요. 뭘 해도요. 그 무뚝뚝한 잇팁이요.', '그리고 맨날 예쁘다고 해요. 뭘 해도요.\n그 무뚝뚝한 잇팁이요.'),
 ('h4', '[calm] 징징대는 건 질색인 사람이, 애인 징징은 다 받아 준대요.', '징징대는 건 질색인 사람이,\n애인 징징은 다 받아 준대요.'),
 ('h5', '[playful] 정작 본인도, 자기가 이렇게 될 줄은 몰랐대요.', '정작 본인도,\n자기가 이렇게 될 줄은 몰랐대요.'),
]
def pages(E):
    return {
     'h1': beat(E, '애인 앞', '초딩 모드', 'istp_standing_centered_hands_in', 'istp_n_paper_plane', 0.4),
     'h2': beat(E, '생선 가시', '다 발라 줌', 'istp_n_a_fish', 'girl_n_istp_touched', 0.5),
     'h3': beat(E, '뭘 해도', '"예쁘다"', 'girl_bowing_slightly_with_an', 'istp_still_deadpan_flat_eyes', 0.35, rs=150),
     'h4': beat(E, '징징 질색', '애인 징징은 OK', 'istp_centered_turning_his_body', 'istp_one_arm_stretched_out', 0.45),
     'h5': beat(E, '본인도', '이럴 줄 몰랐대요', 'istp_struck_by_a_cartoon', 'istp_trying_hard_not_to', 0.35),
    }
