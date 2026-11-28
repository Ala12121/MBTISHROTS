# 근거: c1=1015(배려 = 귀찮게 안 하기) c2=I245·632(말 대신 행동, 허브티 배송) c3=1003(말 끝나기 전에 이미 하고 있음) c4=1023(칭찬은 한 일을 콕 집어서) c5=859(진정시켜 줌)+1003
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
TITLE = ('잇팁식 배려는', '이렇게 생겼어요')
ENDNOTE = None
LINES = [
 ('c1', '[calm] 잇팁식 배려 첫 번째. 일단 귀찮게 안 해요. 그게 배려예요.', '잇팁식 배려 첫 번째.\n일단 귀찮게 안 해요. 그게 배려예요.'),
 ('c2', '[warm] 힘들다고 하면 "힘내" 대신, 다음 날 허브티가 배송돼 와요.', '힘들다고 하면 "힘내" 대신,\n다음 날 허브티가 배송돼 와요.'),
 ('c3', '[surprised] "이것 좀…" 하고 말이 끝나기도 전에, 이미 하고 있고요.', '"이것 좀…" 하고 말이 끝나기도 전에,\n이미 하고 있고요.'),
 ('c4', '[impressed] 칭찬도 "잘했어"가 아니라, "그 부분 정리한 거 좋더라"처럼 콕 집어서 해요.', '칭찬도 "잘했어"가 아니라,\n"그 부분 정리한 거 좋더라"처럼 콕 집어서 해요.'),
 ('c5', '[warm] 내가 실수하면 "괜찮아"가 먼저 나오는데, 그때 이미 수습도 끝나 있어요.', '내가 실수하면 "괜찮아"가 먼저 나오는데,\n그때 이미 수습도 끝나 있어요.'),
]
def pages(E):
    c2 = beat(E, '"요즘 힘들어…"', '다음 날 허브티 도착', 'girl_hugging_a_pillow_tightly', 'girl_use_the_exact_bow', 0.45, rs=110)
    c2[-1]['box'] = (640, 440)
    return {
     'c1': beat(E, '배려 = ?', '귀찮게 안 하기', 'girl_head_tilted_to_the', 'istp_giving_a_small_polite', 0.45),
     'c2': c2,
     'c3': beat(E, '"이것 좀…"', '이미 하는 중', 'girl_centered_cheerfully_pointing_up', 'istp_sitting_and_fixing_a', 0.45),
     'c4': beat(E, '"잘했어"', '"그 부분 좋더라"', 'istp_pointing_with_a_small', 'istp_centered_giving_a_calm', 0.4),
     'c5': beat(E, '"괜찮아"', '수습은 이미 끝', 'girl_bowing_slightly_with_an', 'istp_faint_satisfied_smile_eyes', 0.5),
    }
