# 근거: m1=1001(나는 웃었는데 사진은 무표정) m2=1002(위로 문자 썼다 지웠다 5분) m3=1011(질투 티 안 냄, "오늘 얘기하던 애 누구야?") m4=1027(동물 앞 무장해제) m5=1026(댓글 쓰다 지우고 나감)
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
TITLE = ('잇팁 속마음', '들키는 순간')
ENDNOTE = None
LINES = [
 ('m1', '[playful] "나 그때 엄청 웃었는데?" 해서 사진을 찾아보면요, 무표정이에요.', '"나 그때 엄청 웃었는데?" 해서\n사진을 찾아보면요, 무표정이에요.'),
 ('m2', '[warm] 친구가 힘들다고 하면, 위로 문자 하나를 5분 동안 썼다 지웠다 해요.', '친구가 힘들다고 하면, 위로 문자 하나를\n5분 동안 썼다 지웠다 해요.'),
 ('m3', '[playful] "오늘 얘기하던 사람 누구야?" 이 한마디가, 잇팁의 최대치 질투예요.', '"오늘 얘기하던 사람 누구야?"\n이 한마디가, 잇팁의 최대치 질투예요.'),
 ('m4', '[surprised] 사람한텐 시큰둥한데, 강아지 앞에선 그냥 무장해제고요.', '사람한텐 시큰둥한데,\n강아지 앞에선 그냥 무장해제고요.'),
 ('m5', '[deadpan] 그리고 이 영상에도 댓글 쓰다가, 결국 지우고 나갈 거예요.', '그리고 이 영상에도 댓글 쓰다가,\n결국 지우고 나갈 거예요.'),
]
def pages(E):
    return {
     'm1': beat(E, '"나 웃었는데?"', '사진: 무표정', 'istp_faint_satisfied_smile_eyes', 'istp_n_photo', 0.55),
     'm2': beat(E, '위로 문자', '5분째 썼다 지움', 'istp_holding_a_smartphone_typing', 'istp_holding_a_phone_with2', 0.4),
     'm3': beat(E, '"누구야?"', '= 최대치 질투', 'istp_head_and_small_shoulders3', 'istp_annoyed_flat_squinting_eyes', 0.55),
     'm4': beat(E, '사람: 시큰둥', '강아지: 무장해제', 'istp_waving_one_hand_dismissively', 'istp_n_puppy', 0.45),
     'm5': beat(E, '댓글 쓰는 중…', '지우고 나감', 'istp_sitting_and_typing_on', 'istp_seen_from_the_side', 0.55),
    }
