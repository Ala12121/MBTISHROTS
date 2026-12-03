# 근거(research/istp_more_b.md is25): z1=1·2·3·4 ★★★ z2=1·2 ★★ z3=5·6·8·9·10·11 ★★★ + 각자 방=7 ★(~대요) z4=12·13 ★★ + 배수구 분해=12 ★(~대요) z5=14 ★(~래요)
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
TITLE = ('잇팁 집 특', '혼자 살면 이래요')
ENDNOTE = None
LINES = [
 ('z1', '[calm] 자취하면 외롭다던데, 잇팁은 그 말이 하나도 공감이 안 돼요.', '자취하면 외롭다던데,\n잇팁은 그 말이 하나도 공감이 안 돼요.'),
 ('z2', '[playful] 오히려 본가에 가면 더 불편해요. 내 방이 아니라서요.', '오히려 본가에 가면 더 불편해요.\n내 방이 아니라서요.'),
 ('z3', '[serious] 대신 내 공간에 누가 불쑥 들어오는 건 정말 힘들어해요. 같이 살아도 자기 방은 꼭 있어야 한대요.', '대신 내 공간에 누가 불쑥 들어오는 건 힘들어해요.\n같이 살아도 자기 방은 꼭 있어야 한대요.'),
 ('z4', '[playful] 청소는 거슬리는 데만 그때그때 해요. 배수구가 막히면, 일단 분해부터 한대요.', '청소는 거슬리는 데만 그때그때 해요.\n배수구가 막히면, 일단 분해부터 한대요.'),
 ('z5', '[warm] 그러니까 잇팁이 자기 집에 초대했다면요, 그건 마음을 활짝 열었다는 뜻이래요.', '그러니까 잇팁이 자기 집에 초대했다면요,\n그건 마음을 활짝 열었다는 뜻이래요.'),
]
def pages(E):
    return {
     'z1': beat(E, '자취하면 외롭다?', '하나도 공감 안 됨', 'girl_hugging_a_pillow_tightly', 'istp_leaning_back_relaxed_with', 0.45, ts=110, rs=115),
     'z2': beat(E, '본가에 가면', '더 불편', 'istp_walking_forward_obediently_with', 'istp_centered_standing_stiff_like', 0.45, rs=150),
     'z3': beat(E, '내 공간에 불쑥', '제일 힘듦', 'girl_waving_cheerfully_with_headphones', 'istp_n_b_door_sign', 0.5),
     'z4': beat(E, '청소는', '거슬리는 데만', 'istp_annoyed_flat_squinting_eyes', 'istp_n_b_drain', 0.45),
     'z5': beat(E, '집에 초대했다면', '마음 연 거예요', 'istp_n_b_open_door', 'girl_n_istp_touched', 0.55),
    }
