# 근거(research/istp_more_b.md is28): w1=1·2·3 ★★ w2=5·6 ★★ w3=7·8·9 ★★ w4=10·11·12·9·1 ★★★ w5=13 ★(~대요)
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
TITLE = ('잇팁의 주말', '이렇게 흘러가요')
ENDNOTE = None
LINES = [
 ('w1', '[deadpan] 잇팁의 주말엔 오전이 없어요. 눈 뜨면 이미 오후거든요.', '잇팁의 주말엔 오전이 없어요.\n눈 뜨면 이미 오후거든요.'),
 ('w2', '[playful] 약속이 취소됐다는 연락엔 "아쉽다" 보내 놓고, 속으로는 박수 쳐요.', '약속이 취소됐다는 연락엔 "아쉽다" 보내 놓고,\n속으로는 박수 쳐요.'),
 ('w3', '[calm] 쉬는 날엔 연락이 더 안 돼요. 오히려 출근하는 날에 답장이 빨라요.', '쉬는 날엔 연락이 더 안 돼요.\n오히려 출근하는 날에 답장이 빨라요.'),
 ('w4', '[warm] 침대에서 영상 보고 게임하다 보면 하루가 끝나요. 그게 최고의 주말이에요.', '침대에서 영상 보고 게임하다 보면 하루가 끝나요.\n그게 최고의 주말이에요.'),
 ('w5', '[surprised] 근데 마음 맞는 사람이랑 놀면요, 그 집돌이가 새벽 네 시에 들어온대요.', '근데 마음 맞는 사람이랑 놀면요,\n그 집돌이가 새벽 네 시에 들어온대요.'),
]
def pages(E):
    return {
     'w1': beat(E, '주말 오전', '없음', 'istp_lying_in_bed_under', 'istp_n_b_wake_noon', 0.45, rs=150),
     'w2': beat(E, '"아쉽다ㅠ"', '속으로 박수', 'istp_holding_a_smartphone_typing', 'istp_n_b_secret_cheer', 0.55),
     'w3': beat(E, '쉬는 날엔', '연락 더 안 됨', 'girl_centered_whining_and_pleading', 'istp_sitting_at_an_office', 0.45),
     'w4': beat(E, '침대에서 하루 끝', '최고의 주말', 'istp_n_b_busy_lying', 'istp_faint_satisfied_smile_eyes', 0.6, ts=110),
     'w5': beat(E, '집돌이인데', '새벽 4시 귀가', 'istp_head_and_small_shoulders3', 'istp_n_b_late_night', 0.45),
    }
