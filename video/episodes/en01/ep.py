# en01 엔팁 카톡 특 — 근거: c1=20·456(카톡 느림) / c2=264(웃긴 건 바로 링크) / c3=811(핑퐁은 싫어도 만나자는 진심) / c4=804(기억력=애정, 관심 없으면 또 물음) / c5=804 반전
TITLE = ('엔팁 카톡 특', '답장은 느린데…')
ENDNOTE = None
LINES = [
 ('c1', '[playful] 엔팁한테 카톡 보내면, 답장은 한참 뒤에나 와요.', '엔팁한테 카톡 보내면,\n답장은 한참 뒤에나 와요.'),
 ('c2', '[playful] 근데 웃긴 거 보이면? 링크는 일 초 만에 날아와요.', '근데 웃긴 거 보이면?\n링크는 1초 만에 날아와요.'),
 ('c3', '[warm] 카톡 핑퐁은 귀찮아해도, "만나자"는 진심이에요. 좋아하니까 보자는 거거든요.', '카톡 핑퐁은 귀찮아해도, "만나자"는 진심.\n좋아하니까 보자는 거거든요.'),
 ('c4', '[deadpan] 대신 관심 없는 건 기억을 못 해요. "너 이거 못 먹어?" 세 번째 질문 중.', '대신 관심 없는 건 기억을 못 해요.\n"너 이거 못 먹어?" 세 번째 질문 중.'),
 ('c5', '[warm] 그러니까 엔팁이 내 입맛을 다 외우고 있다면? 답장 느린 건 좀 봐주세요.', '엔팁이 내 입맛을 다 외우고 있다면?\n답장 느린 건 좀 봐주세요.'),
]
def pages(E):
    R, G = E.RED, (110, 110, 120)
    return {
     'c1': [E.text_el('카톡 답장', 540, 600, 130, 0.0, 0.01, G),
            E.img_el('girl_looking_at_her_phone', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('세월아 네월아', 540, 830, 130, 0.45, 0.46, R),
            E.img_el('entp_lying_limp_and_sprawled', 540, 1230, E.B, 0.45)],
     'c2': [E.text_el('웃긴 거 발견', 540, 600, 120, 0.0, 0.01, G),
            E.img_el('entp_hunched_over_a_smartphone', 540, 1230, E.B, 0.0, until=0.5),
            E.text_el('링크 1초 컷', 540, 830, 140, 0.5, 0.51, R),
            E.img_el('entp_holding_up_a_smartphone', 540, 1230, E.B, 0.5)],
     'c3': [E.text_el('카톡 핑퐁 = 귀찮', 540, 600, 115, 0.0, 0.01, G),
            E.img_el('entp_unimpressed_flat_face_half', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('"만나자" = 진심', 540, 830, 130, 0.45, 0.46, R),
            E.img_el('entp_dashing_forward_fast_with', 540, 1230, E.B, 0.45)],
     'c4': [E.text_el('관심 없는 건', 540, 600, 120, 0.0, 0.01, G),
            E.img_el('entp_innocent_bright_clueless_smile', 300, 1220, E.S, 0.0),
            E.text_el('"너 이거 못 먹어?"', 540, 790, 110, 0.45, 0.46, R),
            E.text_el('(세 번째)', 540, 900, 80, 0.7, 0.71, R),
            E.img_el('girl_centered_sulking_with_puffed', 790, 1220, E.S, 0.45)],
     'c5': [E.text_el('내 입맛 다 외움', 540, 600, 120, 0.0, 0.01, G),
            E.img_el('girl_centered_had_a_bright', 540, 1230, E.B, 0.0, until=0.5),
            E.text_el('= 찐 애정', 540, 830, 150, 0.5, 0.51, R),
            E.img_el('entp_pink_blushing_cheeks_hands', 540, 1230, E.B, 0.5)],
    }
