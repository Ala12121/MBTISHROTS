# 근거(research/istp_more_c.md is33): h1=①② ★★ h2=③④⑤⑥⑦ ★★★ h3=⑧ ★(~대요) h4=⑨⑤ ★★ h5=①⑬⑭ ★★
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
TITLE = ('회식 자리의', '잇팁')
ENDNOTE = None
LINES = [
 ('h1', '[playful] 회식에 가면 잇팁은 고기 굽는 자리에 앉아요. 하는 말은 "다 익었어요" 정도고요.', '회식에 가면 잇팁은 고기 굽는 자리에 앉아요.\n하는 말은 "다 익었어요" 정도고요.'),
 ('h2', '[deadpan] 다들 2차 어디 갈지 정하는 사이, 잇팁은 벌써 사라지고 없어요.', '다들 2차 어디 갈지 정하는 사이,\n잇팁은 벌써 사라지고 없어요.'),
 ('h3', '[surprised] 근데 누가 게임을 꺼내면, 조용하던 잇팁이 갑자기 제일 진심이 된대요.', '근데 누가 게임을 꺼내면,\n조용하던 잇팁이 갑자기 제일 진심이 된대요.'),
 ('h4', '[calm] 그리고 집에 오면, 남은 에너지가 0이라 그대로 뻗어요.', '그리고 집에 오면,\n남은 에너지가 0이라 그대로 뻗어요.'),
 ('h5', '[warm] 그래 놓고 다음 모임에 또 나와요. 싫은 게 아니라, 딱 거기까지가 좋은 거예요.', '그래 놓고 다음 모임에 또 나와요.\n싫은 게 아니라, 딱 거기까지가 좋은 거예요.'),
]
def pages(E):
    return {
     'h1': beat(E, '자리: 고기 앞', '"다 익었어요"', 'istp_n_c_tongs', 'istp_centered_giving_a_calm', 0.55),
     'h2': beat(E, '"2차 어디 가?"', '이미 사라짐', 'girl_centered_cheerfully_pointing_up', 'istp_n_c_sneak_out', 0.5),
     'h3': beat(E, '게임 시작', '갑자기 진심', 'istp_still_deadpan_flat_eyes', 'istp_n_c_gamer', 0.45),
     'h4': beat(E, '남은 에너지', '0%', 'istp_walking_forward_obediently_with', 'istp_lying_face_down_flat', 0.5, rs=150),
     'h5': beat(E, '다음 모임', '또 나옴', 'istp_lying_down_comfortably_on', 'istp_walking_happily_and_lightly', 0.4),
    }
