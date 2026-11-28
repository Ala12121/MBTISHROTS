# en04 엔팁 일할 때 — 근거: w1=831(일은 싫은데 비효율 못 봄) / w2=831(결국 고침) / w3=108(말 안 되는 규칙만 싫음) / w4=834(앞에 나서는 자리 즐김, 의견 갈림 ★★★) / w5=865("공무원 안 어울린다" 들음)
TITLE = ('엔팁이 일할 때', '생기는 일')
ENDNOTE = None
LINES = [
 ('w1', '[deadpan] 엔팁, 일은 하기 싫어요. 근데 비효율은 더 못 봐요.', '엔팁, 일은 하기 싫어요.\n근데 비효율은 더 못 봐요.'),
 ('w2', '[playful] 그래서 투덜투덜하면서, 결국 방식을 싹 고쳐 놔요.', '그래서 투덜투덜하면서,\n결국 방식을 싹 고쳐 놔요.'),
 ('w3', '[calm] 규칙을 깨고 싶은 게 아니에요. 말이 안 되는 규칙이 싫은 거예요.', '규칙을 깨고 싶은 게 아니에요.\n말이 안 되는 규칙이 싫은 거예요.'),
 ('w4', '[cheerful] 발표나 레크리에이션처럼 앞에 나서는 자리는 오히려 신나 한대요. 이건 엔팁끼리도 좀 갈리고요.', '발표처럼 앞에 나서는 자리는 오히려 신나 한대요.\n이건 엔팁끼리도 좀 갈리고요.'),
 ('w5', '[deadpan] 그리고 "넌 공무원은 안 어울린다"는 말, 다들 한 번씩 들어 봤대요.', '그리고 "넌 공무원은 안 어울린다"는 말,\n다들 한 번씩 들어 봤대요.'),
]
def pages(E):
    R, G = E.RED, (110, 110, 120)
    return {
     'w1': [E.text_el('일: 하기 싫음', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('entp_leaning_back_relaxed_holding', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('비효율: 더 싫음', 540, 830, 130, 0.45, 0.46, R),
            E.img_el('entp_clenching_both_fists_in', 540, 1230, E.B, 0.45)],
     'w2': [E.text_el('투덜투덜', 540, 600, 130, 0.0, 0.01, G),
            E.img_el('entp_arms_crossed_tightly_stubborn', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('결국 싹 고침', 540, 830, 140, 0.45, 0.46, R),
            E.img_el('entp_n_fixing', 540, 1230, E.B, 0.45)],
     'w3': [E.text_el('규칙 파괴자?', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('entp_innocent_bright_clueless_smile', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('말 안 되는 규칙만', 540, 830, 120, 0.45, 0.46, R),
            E.img_el('entp_unimpressed_flat_face_half', 540, 1230, E.B, 0.45)],
     'w4': [E.text_el('앞에 나서는 자리', 540, 600, 115, 0.0, 0.01, G),
            E.img_el('entp_n_mic', 540, 1230, E.B, 0.0, until=0.6),
            E.text_el('(엔팁끼리도 갈림)', 540, 830, 100, 0.6, 0.61, R),
            E.img_el('entp_standing_stiffly_eyes_glancing', 540, 1230, E.B, 0.6)],
     'w5': [E.text_el('"넌 공무원은…"', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('girl_calmly_saying_a_one', 300, 1220, E.S, 0.0),
            E.text_el('"안 어울려"', 540, 830, 140, 0.5, 0.51, R),
            E.img_el('entp_holding_the_belly_and', 790, 1220, E.S, 0.5)],
    }
