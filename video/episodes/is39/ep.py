# 근거(research/istp_more_c.md is39): b1=①②④⑤⑥ ★★★ b2=① ★(~래요) b3=①⑥⑦ ★★ b4=①③ ★★(막내 옆자리 장면은 ③ ★ → ~대요) b5=①②④⑩⑪ ★★★(의견 갈림)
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
TITLE = ('잇팁이', '팀장이 되면')
ENDNOTE = None
LINES = [
 ('b1', '[impressed] 잇팁이 팀장이 되면 잔소리가 사라져요. 결과만 좋으면, 중간에 뭘 하든 터치가 없거든요.', '잇팁이 팀장이 되면 잔소리가 사라져요.\n결과만 좋으면, 중간에 뭘 하든 터치가 없거든요.'),
 ('b2', '[playful] 연차 쓴다고 하면, 이유도 안 묻고 바로 승인이래요.', '연차 쓴다고 하면,\n이유도 안 묻고 바로 승인이래요.'),
 ('b3', '[deadpan] 대신 보고가 길어지면, "그래서 결론이 뭐야?"가 바로 나와요.', '대신 보고가 길어지면,\n"그래서 결론이 뭐야?"가 바로 나와요.'),
 ('b4', '[warm] 그래도 자기 팀 사람은 은근히 챙겨요. 회식에서 혼자 조용한 막내 옆엔, 꼭 와서 앉는대요.', '그래도 자기 팀 사람은 은근히 챙겨요. 회식에서\n혼자 조용한 막내 옆엔, 꼭 와서 앉는대요.'),
 ('b5', '[calm] 그래서 잇팁 팀장은 평가가 딱 반반이에요. 근데 잘 맞는 쪽은, 이만한 팀장이 없대요.', '그래서 잇팁 팀장은 평가가 딱 반반이에요.\n근데 잘 맞는 쪽은, 이만한 팀장이 없대요.'),
]
def pages(E):
    return {
     'b1': beat(E, '잔소리', '사라짐', 'istp_sitting_at_an_office', 'istp_faint_satisfied_smile_eyes', 0.4),
     'b2': beat(E, '"연차 쓸게요"', '이유 안 묻고 승인', 'girl_bowing_slightly_with_an', 'istp_n_c_stamp', 0.4, rs=110),
     'b3': beat(E, '보고 길어짐', '"결론이 뭐야?"', 'girl_wearing_round_glasses_lecturing', 'istp_annoyed_flat_squinting_eyes', 0.45),
     'b4': beat(E, '조용한 막내', '옆자리엔 팀장', 'girl_n_istp_c_nervous', 'istp_giving_a_small_polite', 0.5),
     'b5': beat(E, '평가: 반반', '맞으면 최고', 'istp_centered_shrugging_with_both', 'istp_chest_puffed_out_proudly', 0.5),
    }
