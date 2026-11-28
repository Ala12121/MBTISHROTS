# ij06 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  f1: 408 ★★★
#  f2: 223 ★★★
#  f3: 1249 ★★★
#  f4: J29 ★★★
#  f5: 225 ★★★
TITLE = ('인프제가 마음 열면', '달라지는 것')
ENDNOTE = None
LINES = [
 ('f1', '[calm] 인프제는 다정함이 기본값이라, 친절하다고 다 호감은 아니에요.', '인프제는 다정함이 기본값이라,\n친절하다고 다 호감은 아니에요.'),
 ('f2', '[warm] 마음을 아직 안 연 인프제는 친절하고, 마음을 연 인프제는 다정해요.', '마음을 아직 안 연 인프제는 친절하고,\n마음을 연 인프제는 다정해요.'),
 ('f3', '[warm] 어릴 때 얘기나 요즘 고민을 먼저 꺼내기 시작하면, 그때 진짜 열린 거고요.', '어릴 때 얘기나 요즘 고민을 꺼내기 시작하면,\n그때 진짜 열린 거고요.'),
 ('f4', '[calm] 혹시 사이가 멀어져도, 인사는 꼭 해요. 먼저 말을 안 걸 뿐이에요.', '혹시 사이가 멀어져도, 인사는 꼭 해요.\n먼저 말을 안 걸 뿐이에요.'),
 ('f5', '[playful] 대신 "넌 원래 이런 애잖아." 이 한마디면, 다시 친절 모드로 돌아가요.', '대신 "넌 원래 이런 애잖아." 이 한마디면,\n다시 친절 모드로 돌아가요.'),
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
     'f1': beat(E, '친절 = 호감?', ('girl_centered_hands_clasped_near', 'infj_centered'), '그냥 기본값', 'infj_standing_politely_with_hands', 0.5),
     'f2': beat(E, '안 열면: 친절', 'infj_gentle_soft_innocent_smile', '열면: 다정', 'infj_hugging_a_big_soft', 0.55),
     'f3': beat(E, '어릴 때 얘기, 요즘 고민', 'infj_n_talk_open', '진짜 열림', 'infj_very_sweet_innocent_smile', 0.6),
     'f4': beat(E, '사이가 멀어져도', 'infj_standing_still_quiet_neutral', '인사는 함', 'infj_n_small_wave', 0.4),
     'f5': beat(E, '"넌 원래 이런 애잖아"', 'girl_calmly_saying_a_one', '다시 친절 모드', 'infj_standing_politely_with_hands', 0.55),
    }
