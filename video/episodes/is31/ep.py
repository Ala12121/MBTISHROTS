# 근거(research/istp_more_c.md is31): q1=①②③④⑦ ★★★ q2=③④② ★★ q3=⑤⑥⑧② ★★★ q4=⑦④③ ★★ q5=④⑨⑩ ★★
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
TITLE = ('잇팁의', '친구 관계 특')
ENDNOTE = None
LINES = [
 ('q1', '[playful] 잇팁은 친한 친구한테도, 먼저 연락하는 일이 거의 없어요.', '잇팁은 친한 친구한테도,\n먼저 연락하는 일이 거의 없어요.'),
 ('q2', '[calm] 근데 몇 달 연락이 없어도, 잇팁 머릿속에선 그냥 계속 친한 사이예요.', '근데 몇 달 연락이 없어도, 잇팁 머릿속에선\n그냥 계속 친한 사이예요.'),
 ('q3', '[warm] 친구 수는 많지 않아요. 대신 한번 친구가 되면, 오래오래 가요.', '친구 수는 많지 않아요.\n대신 한번 친구가 되면, 오래오래 가요.'),
 ('q4', '[playful] 만나면 근황 얘기보다, 오늘 뭐 하고 놀지가 더 중요하고요.', '만나면 근황 얘기보다,\n오늘 뭐 하고 놀지가 더 중요하고요.'),
 ('q5', '[warm] 그러다 친구한테 진짜 큰일이 생기면, 연락 한 번 없던 잇팁이 제일 먼저 달려와요.', '그러다 친구한테 진짜 큰일이 생기면,\n연락 한 번 없던 잇팁이 제일 먼저 달려와요.'),
]
def pages(E):
    return {
     'q1': beat(E, '선톡', '거의 없음', 'istp_holding_up_a_smartphone', 'istp_lying_in_bed_under', 0.5),
     'q2': beat(E, '연락: 몇 달 없음', '사이: 그대로', 'istp_standing_staring_blankly_into', 'istp_faint_satisfied_smile_eyes', 0.45, ts=110),
     'q3': beat(E, '친구 수: 적음', '대신 오래감', 'istp_standing_centered_hands_in', 'istp_giving_a_small_polite', 0.4),
     'q4': beat(E, '근황 토크?', '뭐 하고 놀지!', 'istp_centered_shrugging_with_both', 'istp_jumping_excitedly_with_both', 0.5),
     'q5': beat(E, '친구에게 큰일', '제일 먼저 옴', 'girl_hugging_a_pillow_tightly', 'istp_n_c_run_help', 0.5),
    }
