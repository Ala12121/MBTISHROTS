# 근거(research/istp_more_b.md is29): m1=1·2·3·4·5 ★★★ m2=7·2·8 ★★ m3=2·4·11 ★★ m4=12·13 ★★ m5=14·15·16 ★★ (연봉·재산 비교 없음)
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
TITLE = ('잇팁 돈 쓰는 법', '아끼는 데가 따로 있어요')
ENDNOTE = None
LINES = [
 ('m1', '[calm] 잇팁은 보여주기용엔 돈을 잘 안 써요. 브랜드보다 기능이 먼저예요.', '잇팁은 보여주기용엔 돈을 잘 안 써요.\n브랜드보다 기능이 먼저예요.'),
 ('m2', '[playful] 커피값은 고민하면서, 오래 쓸 물건엔 망설임 없이 지갑을 열어요.', '커피값은 고민하면서,\n오래 쓸 물건엔 망설임 없이 지갑을 열어요.'),
 ('m3', '[impressed] 물건을 사기 전엔 스펙이랑 후기를 끝까지 비교해요. 그래서 물어보면 깔끔하게 정리해 줘요.', '물건을 사기 전엔 스펙이랑 후기를 끝까지 비교해요.\n그래서 물어보면 깔끔하게 정리해 줘요.'),
 ('m4', '[warm] 얻어먹고 그냥 넘어가는 법이 없어요. 밥을 사 주면, 커피는 꼭 자기가 사요.', '얻어먹고 그냥 넘어가는 법이 없어요.\n밥을 사 주면, 커피는 꼭 자기가 사요.'),
 ('m5', '[deadpan] 그래서 돈이 모이냐고요? 모으는 게 아니라, 쓸 데가 없어서 쌓이는 거예요.', '그래서 돈이 모이냐고요? 모으는 게 아니라,\n쓸 데가 없어서 쌓이는 거예요.'),
]
def pages(E):
    return {
     'm1': beat(E, '보여주기용', '기능이 먼저', 'girl_proudly_holding_up_a', 'istp_crossing_both_arms_in', 0.45),
     'm2': beat(E, '커피값은 고민', '오래 쓸 건 바로', 'istp_n_b_coffee_hesitate', 'istp_chest_puffed_out_proudly', 0.45),
     'm3': beat(E, '스펙 · 후기 비교', '물어보면 정리해 줌', 'istp_n_b_compare', 'istp_pointing_with_a_small', 0.45, ts=110, rs=110),
     'm4': beat(E, '밥 사 주면', '커피는 내가', 'istp_sitting_at_a_small', 'istp_n_b_coffee_treat', 0.45),
     'm5': beat(E, '돈이 모여?', '쓸 데가 없어서', 'girl_head_tilted_to_the', 'istp_n_b_piggy', 0.4),
    }
