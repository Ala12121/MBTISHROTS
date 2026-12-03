# 근거(research/istp_more_c.md is37): s1=①② ★★ s2=③④ ★★ s3=⑤⑥ ★★ s4=⑦ ★(~대요) s5=⑧ ★(~래요)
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
TITLE = ('학교 다닐 때', '잇팁')
ENDNOTE = None
LINES = [
 ('s1', '[playful] 수업 시간에 맨 뒷자리에서 졸고 있는 애, 높은 확률로 잇팁이에요.', '수업 시간에 맨 뒷자리에서 졸고 있는 애,\n높은 확률로 잇팁이에요.'),
 ('s2', '[deadpan] 조별 과제 회의가 길어지면, 제일 먼저 "그래서 내 파트가 뭐야?" 하고 물어요.', '조별 과제 회의가 길어지면, 제일 먼저\n"그래서 내 파트가 뭐야?" 하고 물어요.'),
 ('s3', '[impressed] 시험공부는 벼락치기로 하는데, 나올 부분만 기가 막히게 골라서 해요.', '시험공부는 벼락치기로 하는데,\n나올 부분만 기가 막히게 골라서 해요.'),
 ('s4', '[surprised] 평소엔 존재감이 없다가, 교실 프로젝터가 고장 나면 제일 먼저 나선대요.', '평소엔 존재감이 없다가, 교실 프로젝터가\n고장 나면 제일 먼저 나선대요.'),
 ('s5', '[deadpan] 그리고 시험 끝나고 "잘 봤어?" 물어보면, 대답은 늘 하나래요. "그냥."', '그리고 시험 끝나고 "잘 봤어?" 물어보면,\n대답은 늘 하나래요. "그냥."'),
]
def pages(E):
    return {
     's1': beat(E, '맨 뒷자리', '졸고 있음', 'istp_sitting_at_a_school', 'istp_n_c_desk_sleep', 0.45),
     's2': beat(E, '회의 길어짐', '"내 파트 뭐야?"', 'girl_wearing_round_glasses_lecturing', 'istp_pointing_with_a_small', 0.45),
     's3': beat(E, '시험: 벼락치기', '나올 데만 콕', 'istp_lying_down_comfortably_on', 'istp_n_c_cram', 0.4),
     's4': beat(E, '프로젝터 고장', '잇팁 출동', 'girl_surrounded_by_scribbled_spiral', 'istp_n_c_fixing_projector', 0.5),
     's5': beat(E, '"잘 봤어?"', '"그냥."', 'girl_centered_hands_clasped_near', 'istp_standing_flat_dash_eyes', 0.65, rs=150),
    }
