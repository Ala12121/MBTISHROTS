# ij04 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  d1: 1255 ★★★
#  d2: 1302 ★★
#  d3: 426 ★★
#  d4: 1303 ★
#  d5: 219 ★★★
TITLE = ('인프제 연락', '특징 5')
ENDNOTE = None
LINES = [
 ('d1', '[serious] 인프제의 "다음에 밥 먹자"는 빈말이 아니에요. 진짜로 날짜를 물어봐요.', '인프제의 "다음에 밥 먹자"는 빈말이 아니에요.\n진짜로 날짜를 물어봐요.'),
 ('d2', '[playful] 댓글 하나를 십오 분 동안 다듬고, 올리기 직전에 지워요.', '댓글 하나를 15분 동안 다듬고,\n올리기 직전에 지워요.'),
 ('d3', '[calm] 전화보다 문자가 편해요. 근데 마음 맞는 사람이랑은 몇 시간씩 통화해요.', '전화보다 문자가 편해요. 근데 마음 맞는\n사람이랑은 몇 시간씩 통화해요.'),
 ('d4', '[playful] 통화를 끝낼 때 그 어색한 틈을 못 견뎌서, 먼저 뚝 끊는대요.', '통화 끝날 때 그 어색한 틈을 못 견뎌서,\n먼저 뚝 끊는대요.'),
 ('d5', '[cheerful] 그리고 답장이 좀 늦는다면, 장문을 쓰는 중이에요.', '그리고 답장이 좀 늦는다면,\n장문을 쓰는 중이에요.'),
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
     'd1': beat(E, '"다음에 밥 먹자"', 'infj_standing_politely_with_hands', '빈말 X, 날짜 나옴', 'infj_holding_a_pen_and', 0.5),
     'd2': beat(E, '댓글 15분 작성', 'infj_holding_a_smartphone_with', '올리기 직전 삭제', 'infj_n_delete_relief', 0.55),
     'd3': beat(E, '전화 < 문자', 'infj_n_phone_ring', '그 사람이면 몇 시간', 'infj_n_long_call', 0.4),
     'd4': beat(E, '통화 끝, 어색한 틈', 'infj_awkward_stiff_smile_with', '먼저 끊음 (뚝)', 'infj_n_hang_up', 0.6),
     'd5': beat(E, '답장이 늦다?', 'girl_head_tilted_to_the', '장문 쓰는 중', 'infj_holding_a_smartphone_from', 0.5),
    }
