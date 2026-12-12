# 근거(research/entp_more_a.md): e1=en20-1★★(애인 카톡엔 하트·애칭) e2=en20-2★★★(칭찬·리액션에 약함, "나 잘했지?") e3=en20-3★★(애인 고민엔 진지하게 같이 해결) e4=en20-4★(제멋대로인데 애인한텐 원하는 걸 계속 물어봄→"~래요") e5=en20-5★(친구들이 안 믿음→"~래요")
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
TITLE = ('애인한테만', '보이는 엔팁')
ENDNOTE = None
LINES = [
 ('e1', '[playful] 밖에선 시니컬한 엔팁, 애인 카톡에선 하트랑 애칭이 쏟아져요.', '밖에선 시니컬한 엔팁,\n애인 카톡에선 하트랑 애칭이 쏟아져요.'),
 ('e2', '[cheerful] 그리고 칭찬받으러 와요. "나 잘했지? 내 말 맞지?" 칭찬 한마디면, 하루 종일 신나요.', '그리고 칭찬받으러 와요. "나 잘했지? 내 말 맞지?"\n칭찬 한마디면, 하루 종일 신나요.'),
 ('e3', '[warm] 애인이 고민을 꺼내면, 장난기 싹 빼고 밤새 같이 방법을 찾아요.', '애인이 고민을 꺼내면, 장난기 싹 빼고\n밤새 같이 방법을 찾아요.'),
 ('e4', '[surprised] 자기 마음대로 하던 사람이, 애인한텐 "넌 뭐 하고 싶어?"를 자꾸 물어본대요.', '자기 마음대로 하던 사람이, 애인한텐\n"넌 뭐 하고 싶어?"를 자꾸 물어본대요.'),
 ('e5', '[deadpan] 그래서 이 얘기를 친구들한테 하면, 아무도 안 믿는대요.', '그래서 이 얘기를 친구들한테 하면,\n아무도 안 믿는대요.'),
]
def pages(E):
    return {
     'e1': beat(E, '밖에선 시니컬', '애인 카톡엔 하트', 'entp_unimpressed_flat_face_half', 'entp_n_a_hearts_phone', 0.4),
     'e2': beat(E, '애인한테만', '"나 잘했지?"', 'entp_n_a_tease', 'entp_n_a_praise_me', 0.3, rs=140),
     'e3': beat(E, '애인이 고민 얘기하면', '밤새 같이 고민', 'girl_hugging_a_pillow_tightly', 'entp_n_night_search', 0.4, ts=105),
     'e4': beat(E, '제멋대로였는데', '"넌 뭐 하고 싶어?"', 'entp_smug_know_it_all', 'entp_n_a_ask', 0.45, rs=120),
     'e5': beat(E, '친구들한테 말하면', '아무도 안 믿음', 'girl_n_entp_amazed', 'entp_n_halo', 0.4),
    }
