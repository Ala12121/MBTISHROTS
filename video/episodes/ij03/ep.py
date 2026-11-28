# ij03 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  c1: 202·403 ★★★
#  c2: 230 ★★★
#  c3: 207 ★★★
#  c4: 1301 ★★
#  c5: 1218 ★★★
TITLE = ('인프제 일상', '특징 5')
ENDNOTE = None
LINES = [
 ('c1', '[playful] 약속 잡히면 설레다가, 나가기 직전엔 "왜 잡았지?" 싶고, 막상 나가면 제일 신나게 놀아요.', '약속 잡히면 설레다가, 직전엔 "왜 잡았지?"\n막상 나가면 제일 신나게 놀아요.'),
 ('c2', '[deadpan] 회사에선 제일 부지런한데, 집에 오면 나무늘보가 돼요.', '회사에선 제일 부지런한데,\n집에 오면 나무늘보가 돼요.'),
 ('c3', '[playful] 계획은 꼼꼼하게 세워요. 안 지키는 것까지 계획에 들어 있고요.', '계획은 꼼꼼하게 세워요.\n안 지키는 것까지 계획에 들어 있고요.'),
 ('c4', '[calm] 비 오는 날을 좋아해요. 세상이 조금 조용해지거든요.', '비 오는 날을 좋아해요.\n세상이 조금 조용해지거든요.'),
 ('c5', '[playful] 물론 우산은 챙겼죠. 걸어 다니는 걱정 인형이라, 가방에 모든 경우의 수가 들어 있거든요.', '물론 우산은 챙겼죠. 걸어 다니는 걱정 인형이라\n가방에 모든 경우의 수가 들어 있거든요.'),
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
     'c1': [E.text_el('약속 잡힘: 설렘', 540, 550, _fit(E, '약속 잡힘: 설렘', 110), 0.0, 0.01, G), *_P(E, 'infj_touched_and_happy_both', 0.0, until=0.3), E.text_el('직전: 왜 잡았지…', 540, 670, _fit(E, '직전: 왜 잡았지…', 110), 0.3, 0.31, G), *_P(E, 'infj_n_door_regret', 0.3, until=0.62), E.text_el('나가면 제일 신남', 540, 820, _fit(E, '나가면 제일 신남', 130), 0.62, 0.63, E.RED), *_P(E, 'infj_n_jump', 0.62)],
     'c2': beat(E, '회사: 제일 부지런', 'infj_holding_a_clipboard_and', '집: 나무늘보', 'infj_n_sloth_couch', 0.5),
     'c3': beat(E, '계획 꼼꼼', 'infj_holding_a_pen_and', '안 지키는 것도 계획', 'infj_smiling_gently_with_closed', 0.45),
     'c4': beat(E, '비 오는 날', 'infj_standing_still_quiet_neutral', '세상이 조용해서 좋음', 'infj_n_umbrella_rain', 0.4),
     'c5': beat(E, '걸어 다니는 걱정 인형', 'infj_standing_still_with_a', '가방 = 경우의 수 전부', 'infj_n_big_backpack', 0.5),
    }
