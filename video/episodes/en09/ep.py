# en09 엔팁이 곁에 있으면 (칭찬형) — 근거: g1=237(지나가듯 한 말 기억해서 챙김) / g2=438(혼자 있는 사람 끌어내 같이 놂) / g3=640(망한 일도 "이것도 추억") / g4=665(솔직, 빈말 안 함) / g5=617(한결같음)
TITLE = ('엔팁이 곁에 있으면', '생기는 일')
ENDNOTE = None
LINES = [
 ('g1', '[warm] 지나가듯 한 말을 기억했다가, 몇 주 뒤에 챙겨 와요.', '지나가듯 한 말을 기억했다가,\n몇 주 뒤에 챙겨 와요.'),
 ('g2', '[cheerful] 구석에 혼자 있는 사람을, 꼭 끌고 나와서 같이 놀아요.', '구석에 혼자 있는 사람을,\n꼭 끌고 나와서 같이 놀아요.'),
 ('g3', '[playful] 일이 완전히 망해도, "이것도 다 추억이지" 하고 웃어요.', '일이 완전히 망해도,\n"이것도 다 추억이지" 하고 웃어요.'),
 ('g4', '[calm] 빈말을 안 해요. 그래서 엔팁의 "좋다"는, 진짜 좋은 거예요.', '빈말을 안 해요. 그래서 엔팁의 "좋다"는,\n진짜 좋은 거예요.'),
 ('g5', '[warm] 그리고 한결같아요. 십 년 뒤에도 그 텐션 그대로예요.', '그리고 한결같아요.\n10년 뒤에도 그 텐션 그대로예요.'),
]
def pages(E):
    R, G = E.RED, (110, 110, 120)
    return {
     'g1': [E.text_el('지나가듯 한 말', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('girl_calmly_saying_a_one', 300, 1220, E.S, 0.0),
            E.text_el('몇 주 뒤 챙김', 540, 830, 140, 0.45, 0.46, R),
            E.img_el('entp_holding_a_small_plain', 790, 1220, E.S, 0.45)],
     'g2': [E.text_el('구석에 혼자', 540, 600, 130, 0.0, 0.01, G),
            E.img_el('girl_peeking_out_from_behind', 300, 1220, E.S, 0.0),
            E.text_el('끌고 나와 같이 놂', 540, 830, 120, 0.45, 0.46, R),
            E.img_el('entp_reaching_one_arm_forward', 790, 1220, E.S, 0.45)],
     'g3': [E.text_el('완전 망함', 540, 600, 135, 0.0, 0.01, G),
            E.img_el('girl_centered_whining_and_pleading', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('"이것도 추억"', 540, 830, 140, 0.45, 0.46, R),
            E.img_el('entp_holding_the_belly_and', 540, 1230, E.B, 0.45)],
     'g4': [E.text_el('빈말 X', 540, 600, 140, 0.0, 0.01, G),
            E.img_el('entp_unimpressed_flat_face_half', 540, 1230, E.B, 0.0, until=0.4),
            E.text_el('"좋다" = 진짜 좋음', 540, 830, 120, 0.4, 0.41, R),
            E.img_el('entp_n_thumbsup', 540, 1230, E.B, 0.4)],
     'g5': [E.text_el('한결같음', 540, 600, 135, 0.0, 0.01, G),
            E.img_el('entp_wearing_a_cone_party', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('10년 뒤에도 그대로', 540, 830, 120, 0.45, 0.46, R),
            E.img_el('entp_both_arms_raised_in', 540, 1230, E.B, 0.45)],
    }
