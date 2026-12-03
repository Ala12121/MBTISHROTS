# 근거: j1=is18-1★★★(질투는 해도 유발은 안 함) j2=is18-2★★(자존심+티 내기 귀찮음→"~대요") j3=is18-3★(화제 돌리기, 나중에 질투였구나→"~대요") j4=is18-4★(언팔했다 재팔로우→"~대요") j5=is18-5★★★(잇팁끼리도 갈림). is02 "누구야?"·is10 "꽁꽁 숨김"과 안 겹치게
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
TITLE = ('잇팁의', '질투 표현법')
ENDNOTE = None
LINES = [
 ('j1', '[playful] 잇팁도 질투해요. 근데 질투 유발은 절대 안 해요. 그건 유치하다고 생각하거든요.', '잇팁도 질투해요. 근데 질투 유발은 절대 안 해요.\n그건 유치하다고 생각하거든요.'),
 ('j2', '[deadpan] 티를 안 내는 이유요? 자존심도 상하고, 티 내는 방법 생각하는 것도 귀찮대요.', '티를 안 내는 이유요? 자존심도 상하고,\n티 내는 방법 생각하는 것도 귀찮대요.'),
 ('j3', '[calm] 대신 그 사람 얘기가 나오면 슬쩍 화제를 돌려요. 본인도 나중에야 "아, 그게 질투였네" 한대요.', '대신 그 사람 얘기가 나오면 슬쩍 화제를 돌려요.\n본인도 나중에야 "아, 그게 질투였네" 한대요.'),
 ('j4', '[surprised] 썸 타던 사람이 연애한다니까, 조용히 팔로우를 끊었다가, 며칠 뒤에 다시 팔로우했대요.', '썸 타던 사람이 연애한다니까, 조용히\n팔로우를 끊었다가 며칠 뒤에 다시 팔로우했대요.'),
 ('j5', '[playful] 사실 이건 잇팁끼리도 갈려요. 질투 안 한다, 한다, 그리고 하는 척만 한다까지요.', '사실 이건 잇팁끼리도 갈려요.\n질투 안 한다, 한다, 그리고 하는 척만 한다까지요.'),
]
def pages(E):
    return {
     'j1': beat(E, '질투: 함', '질투 유발: 절대 X', 'istp_n_a_jealous', 'istp_crossing_both_arms_in', 0.4, rs=115),
     'j2': beat(E, '티 내기?', '자존심 + 귀찮음', 'istp_head_and_small_shoulders3', 'istp_lying_face_down_flat', 0.4),
     'j3': beat(E, '그 사람 얘기 나오면', ['슬쩍 화제 전환', '"아, 그게 질투였네"'], 'istp_looking_away_and_whistling', 'istp_a_light_bulb_turning', 0.45, ts=105, rs=105),
     'j4': beat(E, '연애한다니까', '언팔 → 재팔로우', 'istp_holding_his_phone_sneaking', 'istp_holding_a_phone_with2', 0.4),
     'j5': beat(E, '잇팁끼리도 갈림', ['안 함 / 함', '하는 척만 함'], 'istp_centered_shrugging_with_both', 'istp_trying_hard_not_to', 0.35, rs=120),
    }
