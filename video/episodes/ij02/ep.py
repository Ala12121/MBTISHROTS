# ij02 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  b1: J12 ★★★
#  b2: 1205 ★★★
#  b3: 1258 ★★
#  b4: 1257 ★★
#  b5: 1207 ★★★
TITLE = ('인프제가 연애하면', '생기는 일 5')
ENDNOTE = None
LINES = [
 ('b1', '[calm] 인프제는 사귀자는 말을 가볍게 안 해요. 그 한마디에 꽤 먼 미래까지 생각해 두거든요.', '사귀자는 말을 가볍게 안 해요.\n그 한마디에 꽤 먼 미래까지 생각해 두거든요.'),
 ('b2', '[warm] 상대를 고쳐 쓰려고 하지 않아요. 대신 처음부터 잘 맞는 사람을 오래 찾아요.', '상대를 고쳐 쓰려고 하지 않아요.\n대신 처음부터 잘 맞는 사람을 오래 찾아요.'),
 ('b3', '[cheerful] 그 사람의 작은 행동 하나에, 하루 종일 기분이 좋아요.', '그 사람의 작은 행동 하나에,\n하루 종일 기분이 좋아요.'),
 ('b4', '[warm] 혼자만의 루틴이 확실한 사람인데, 그 루틴에 내 자리를 하나 만들어 줘요.', '혼자만의 루틴이 확실한 사람인데,\n그 루틴에 내 자리를 하나 만들어 줘요.'),
 ('b5', '[serious] 그리고 장난으로라도 헤어지자는 말은 금지예요. 인프제한텐 농담으로 안 들리거든요.', '장난으로라도 "헤어지자"는 금지예요.\n인프제한텐 농담으로 안 들리거든요.'),
]
G = (110, 110, 120)
def _fit(E, txt, s, maxw=960):
    while E._tw(txt, s) > maxw and s > 60: s -= 5
    return s
def _P(E, p, t0, until=None):
    if isinstance(p, str): return [E.img_el(p, 540, 1230, E.B, t0, until=until)]
    return [E.img_el(n, x, 1220, E.S, t0, until=until) for n, x in zip(p, (300, 790))]
def beat(E, top, p1, bot, p2, c=0.45, ts=125, bs=130):
    return [E.text_el(top, 540, 600, _fit(E, top, ts), 0.0, 0.01, G), *_P(E, p1, 0.0, until=c),
            E.text_el(bot, 540, 800, _fit(E, bot, bs), c, c + 0.01, E.RED), *_P(E, p2, c)]
def myth(E, m, p1, r, p2, c=0.45):
    return [E.text_el('[오해]', 540, 545, 75, 0.0, 0.01, G), E.text_el(m, 540, 645, _fit(E, m, 115), 0.0, 0.01, G), *_P(E, p1, 0.0, until=c),
            E.text_el('[진짜]', 540, 775, 75, c, c + 0.01, E.RED), E.text_el(r, 540, 880, _fit(E, r, 130), c, c + 0.01, E.RED), *_P(E, p2, c)]

def pages(E):
    return {
     'b1': beat(E, '"사귀자" 한마디', 'infj_standing_with_an_expressionless', '= 먼 미래까지 생각', 'infj_n_telescope', 0.45),
     'b2': beat(E, '고쳐 쓰기 X', 'infj_arms_crossed_firmly_calm', '처음부터 맞는 사람', 'infj_n_puzzle', 0.45),
     'b3': beat(E, '작은 행동 하나', 'girl_waving_cheerfully_with_headphones', '하루 종일 행복', 'infj_touched_and_happy_both', 0.5),
     'b4': beat(E, '혼자만의 루틴', 'infj_centered2', '내 자리 추가', 'infj_n_pat_seat', 0.5),
     'b5': beat(E, '장난: "헤어지자"', 'girl_calmly_saying_a_one', '금지! 농담 아님', 'infj_n_x_arms', 0.5),
    }
