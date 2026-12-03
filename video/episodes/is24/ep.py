# 근거(research/istp_more_b.md is24): s1=1·2·3·4·8 ★★★ s2=5·3·6 ★★ s3=4·1·2·7 ★★★ s4=9·10/11·12 ★★ s5=4 ★(~대요)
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
TITLE = ('잇팁 쇼핑 특', '사는 법이 달라요')
ENDNOTE = None
LINES = [
 ('s1', '[calm] 잇팁은 살 걸 정해 놓고 들어가요. 그리고 그것만 사서 바로 나와요.', '잇팁은 살 걸 정해 놓고 들어가요.\n그리고 그것만 사서 바로 나와요.'),
 ('s2', '[playful] 쇼핑 체력은 딱 30분이에요. 그 이상 돌면 표정부터 꺼져요.', '쇼핑 체력은 딱 30분이에요.\n그 이상 돌면 표정부터 꺼져요.'),
 ('s3', '[impressed] 고민도 짧아요. 필요하다 싶으면 바로 카트에 담아요.', '고민도 짧아요.\n필요하다 싶으면 바로 카트에 담아요.'),
 ('s4', '[calm] 옷은 무난하고 심플한 걸로. 마음에 드는 건, 비슷한 걸 또 사요.', '옷은 무난하고 심플한 걸로.\n마음에 드는 건, 비슷한 걸 또 사요.'),
 ('s5', '[deadpan] 그래서 친구가 가게 열 군데를 돌고 결국 안 사면요, 속이 다 탄대요.', '그래서 친구가 가게 열 군데를 돌고\n결국 안 사면요, 속이 다 탄대요.'),
]
def pages(E):
    return {
     's1': beat(E, '살 것만 정해서', '사면 바로 나옴', 'istp_n_b_shopping_list', 'istp_walking_happily_and_lightly', 0.45, ts=110),
     's2': beat(E, '쇼핑 체력', '30분', 'girl_excitedly_holding_up_two', 'istp_lying_down_comfortably_on', 0.45, rs=150),
     's3': beat(E, '고민?', '바로 카트로', 'istp_confidently_holding_out_a', 'istp_n_b_cart', 0.3),
     's4': beat(E, '무난 · 심플', '맘에 들면 또 삼', 'istp_standing_centered_hands_in', 'istp_n_b_same_shirts', 0.45),
     's5': beat(E, '열 군데 돌고 안 삼', '속 터짐', 'girl_surrounded_by_scribbled_spiral', 'istp_annoyed_flat_squinting_eyes', 0.6, ts=105),
    }
