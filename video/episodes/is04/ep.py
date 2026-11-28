# 근거: f1=826(집안 대화 짧고 각자 알아서) f2=826(아픈 데만 챙김) f3=830(기념일은 까먹어도 부모님 생신만 달력에) f4=I669("누가 그랬어?") f5=828(자식 앞에선 딴사람)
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
TITLE = ('잇팁 가족 특', '집에선 이래요')
ENDNOTE = None
LINES = [
 ('f1', '[playful] 잇팁네 집 대화는 짧아요. "밥 먹었어?" "어." 이걸로 끝이에요.', '잇팁네 집 대화는 짧아요.\n"밥 먹었어?" "어." 이걸로 끝이에요.'),
 ('f2', '[warm] 근데 누가 아프다고 하면요, 말없이 약부터 사 와요.', '근데 누가 아프다고 하면요,\n말없이 약부터 사 와요.'),
 ('f3', '[impressed] 기념일은 잘 까먹으면서, 부모님 생신만은 달력에 딱 적어 둬요.', '기념일은 잘 까먹으면서,\n부모님 생신만은 달력에 딱 적어 둬요.'),
 ('f4', '[serious] 가족이 속상한 일을 당하고 오면, 딱 한마디 해요. "누가 그랬어?"', '가족이 속상한 일을 당하고 오면,\n딱 한마디 해요. "누가 그랬어?"'),
 ('f5', '[playful] 그리고 자기 자식 앞에선요, 완전히 딴사람이 돼요.', '그리고 자기 자식 앞에선요,\n완전히 딴사람이 돼요.'),
]
def pages(E):
    return {
     'f1': beat(E, '"밥 먹었어?"', '"어." 끝', 'istp_sitting_at_a_small', 'istp_centered_giving_a_calm', 0.5),
     'f2': beat(E, '"나 아파…"', '말없이 약 사 옴', 'girl_hugging_a_pillow_tightly', 'istp_n_medicine', 0.45),
     'f3': beat(E, '기념일?', '부모님 생신만 ○', 'istp_head_and_small_shoulders', 'istp_n_calendar', 0.4),
     'f4': beat(E, '가족이 속상함', '"누가 그랬어?"', 'girl_centered_whining_and_pleading', 'istp_rolling_up_his_sleeves', 0.6),
     'f5': beat(E, '평소: 무뚝뚝', '자식 앞: 딴사람', 'istp_facing_front_deadpan_two', 'istp_n_silly', 0.45),
    }
