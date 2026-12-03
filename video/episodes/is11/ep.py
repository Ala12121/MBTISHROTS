# 근거(research/istp_more_a.md): u1=is11-1★★★(티 안 냄) u2=is11-2★★★(말 걸면 대답 짧아짐) u3=is11-3★(톡 알림만 켜 둠→"~대요") u4=is11-4★★★(들키면 아닌 척, 몇 년 혼자 좋아함) u5=is11-5★(잇팁끼리 두 달 짝사랑→"~대요")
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
TITLE = ('잇팁이', '짝사랑할 때')
ENDNOTE = None
LINES = [
 ('u1', '[playful] 잇팁이 짝사랑하면요, 주변에선 아무도 몰라요. 티 내면 큰일 나는 줄 알거든요.', '잇팁이 짝사랑하면요, 주변에선 아무도 몰라요.\n티 내면 큰일 나는 줄 알거든요.'),
 ('u2', '[playful] 오히려 그 사람이 말을 걸면, 대답이 더 짧아져요. 싫어서가 아니라 쑥스러워서요.', '오히려 그 사람이 말을 걸면, 대답이 더 짧아져요.\n싫어서가 아니라 쑥스러워서요.'),
 ('u3', '[warm] 먼저 연락은 절대 못 하면서, 그 사람 톡 알림만 켜 둔대요.', '먼저 연락은 절대 못 하면서,\n그 사람 톡 알림만 켜 둔대요.'),
 ('u4', '[calm] 들키면요? 이 악물고 아닌 척해요. 그러고는 몇 년을 혼자 좋아해요.', '들키면요? 이 악물고 아닌 척해요.\n그러고는 몇 년을 혼자 좋아해요.'),
 ('u5', '[surprised] 그래서 잇팁끼리 좋아하면요, 서로 짝사랑인 줄 알고 두 달을 그냥 보냈대요.', '그래서 잇팁끼리 좋아하면요,\n서로 짝사랑인 줄 알고 두 달을 그냥 보냈대요.'),
]
def pages(E):
    return {
     'u1': beat(E, '짝사랑 중', '아무도 모름', 'istp_standing_centered_hands_in', 'istp_looking_away_and_whistling', 0.5),
     'u2': beat(E, '그 사람이 말 걸면', '대답이 더 짧아짐', None, None, 0.5, ts=110, two1=('girl_centered_cheerfully_pointing_up', 'istp_standing_centered_hands_in'), two2=('girl_head_tilted_to_the', 'istp_n_a_stiff_blush')),
     'u3': beat(E, '선톡: 절대 못 함', '그 사람 알림만 ON', 'istp_holding_his_phone_sneaking', 'istp_n_a_phone_bell', 0.5, ts=110, rs=115),
     'u4': beat(E, '들키면?', ['이 악물고 아닌 척', '몇 년 혼자 좋아함'], 'istp_struck_by_a_cartoon', 'istp_n_a_deny', 0.3, rs=105),
     'u5': beat(E, '잇팁 + 잇팁', '서로 짝사랑인 줄', None, None, 0.45, two1=('istp_looking_away_and_whistling', 'istp_holding_his_phone_sneaking'), two2=('istp_still_deadpan_flat_eyes', 'istp_n_a_stiff_blush')),
    }
