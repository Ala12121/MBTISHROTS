# ij08 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  h1: 1311 ★★★
#  h2: 1311 ★★★
#  h3: J13 ★★★
#  h4: J13 ★★★
#  h5: 637 ★★★
TITLE = ('인프제가 듣고 싶은 말', '4가지')
ENDNOTE = '(좋아하면 이런 영상부터 찾아본대요)'
LINES = [
 ('h1', '[warm] 인프제가 듣고 싶은 말, 첫 번째. "여기까지 오느라 고생 많았지." 이 한마디면 다 풀려요.', '첫 번째, "여기까지 오느라 고생 많았지."\n이 한마디면 다 풀려요.'),
 ('h2', '[warm] 두 번째, "네가 했던 말, 나 다 기억해." 이 말엔 바로 녹아요.', '두 번째, "네가 했던 말, 나 다 기억해."\n이 말엔 바로 녹아요.'),
 ('h3', '[playful] 세 번째는 칭찬인데요. 외모 칭찬은 고맙게, 예의로 듣고 넘겨요.', '세 번째는 칭찬인데요.\n외모 칭찬은 고맙게, 예의로 듣고 넘겨요.'),
 ('h4', '[surprised] 근데 생각이나 마음씨를 콕 집어서 칭찬하면? 거의 고백으로 들어요.', '근데 생각이나 마음씨를 콕 집어 칭찬하면?\n거의 고백으로 들어요.'),
 ('h5', '[warm] 마지막은 사실 말이 아니어도 돼요. 누가 알아봐 주기만 하면, 그걸로 충분하거든요.', '마지막은 사실 말이 아니어도 돼요.\n누가 알아봐 주기만 하면, 그걸로 충분하거든요.'),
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
     'h1': beat(E, '"고생 많았지"', 'girl_centered_hands_clasped_near', '이걸로 다 풀림', 'infj_touched_and_happy_both', 0.75),
     'h2': beat(E, '"네 말 다 기억해"', 'girl_calmly_saying_a_one', '바로 녹음', 'infj_n_blush_melt', 0.7),
     'h3': beat(E, '외모 칭찬', 'girl_excitedly_holding_up_two', '예의로 들음', 'infj_standing_politely_with_hands', 0.5),
     'h4': beat(E, '마음씨 콕 집은 칭찬', 'girl_centered_cheerfully_pointing_up', '= 고백급', 'infj_n_heart_arrow', 0.62),
     'h5': beat(E, '말 없어도 됨', 'infj_centered2', '알아봐 주면 충분', 'infj_hugging_a_big_soft', 0.45),
    }
