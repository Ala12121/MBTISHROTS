# 근거: d1=802(감성 발라드·오글 콘텐츠 바로 뒤로가기) d2=802(오글 멘트) d3=805(좋은 향·목소리에 약하대요 ★) d4=I8("화났어?")+801(표정 주름 없음 밈) d5=838(후배한테 존댓말: 말 놓으면 밥 사야 해서, 밈)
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
TITLE = ('잇팁 일상 특', '두 번째')
ENDNOTE = None
LINES = [
 ('d1', '[playful] 감성 가득한 영상이 뜨면요, 1초 만에 뒤로 가기 눌러요.', '감성 가득한 영상이 뜨면요,\n1초 만에 뒤로 가기 눌러요.'),
 ('d2', '[deadpan] 오글거리는 멘트도 마찬가지예요. 듣는 순간 얼굴이 굳어요.', '오글거리는 멘트도 마찬가지예요.\n듣는 순간 얼굴이 굳어요.'),
 ('d3', '[playful] 그 대신, 좋은 향기랑 좋은 목소리엔 약하대요.', '그 대신, 좋은 향기랑\n좋은 목소리엔 약하대요.'),
 ('d4', '[deadpan] 무표정이라 평생 "화났어?" 소리를 듣지만, 덕분에 표정 주름은 없대요.', '무표정이라 평생 "화났어?" 소리를 듣지만,\n덕분에 표정 주름은 없대요.'),
 ('d5', '[playful] 후배한테도 꼬박꼬박 존댓말 쓰는 이유요? 말 놓으면 밥 사 줘야 해서래요.', '후배한테도 꼬박꼬박 존댓말 쓰는 이유요?\n말 놓으면 밥 사 줘야 해서래요.'),
]
def pages(E):
    return {
     'd1': beat(E, '감성 영상', '1초 만에 뒤로 가기', 'istp_holding_up_a_smartphone', 'istp_centered_turning_his_body', 0.4, rs=115),
     'd2': beat(E, '오글 멘트', '얼굴 굳음', 'girl_centered_hands_clasped_near', 'istp_standing_staring_blankly_into', 0.45),
     'd3': beat(E, '좋은 향기 · 목소리', '약하대요', 'istp_standing_centered_hands_in', 'istp_n_sniff', 0.35, ts=110),
     'd4': beat(E, '"화났어?"', '대신 주름 없음', 'girl_peeking_out_from_behind', 'istp_secretly_checking_his_hood', 0.5),
     'd5': beat(E, '후배한테 존댓말', '말 놓으면 밥 사야 함', 'istp_bowing_sincerely_with_both', 'istp_confidently_holding_out_a', 0.55, ts=115, rs=105),
    }
