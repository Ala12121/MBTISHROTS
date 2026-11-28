# ij05 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  e1: 429 ★★★
#  e2: 430 ★★★
#  e3: 431 ★★
#  e4: 432 ★★
#  e5: 416 ★★★
TITLE = ('회사에서 인프제', '특징 5')
ENDNOTE = None
LINES = [
 ('e1', '[calm] 인프제는 출근하면 회사 모드 스위치를 켜요. 집에서랑은 거의 다른 사람이에요.', '출근하면 회사 모드 스위치를 켜요.\n집에서랑은 거의 다른 사람이에요.'),
 ('e2', '[deadpan] 그래서 다들 친절하다고 하는데, 일정 선 이상은 잘 안 친해져요.', '그래서 다들 친절하다고 하는데,\n일정 선 이상은 잘 안 친해져요.'),
 ('e3', '[warm] 동료가 머리 자른 걸 제일 먼저 알아채요. 근데 아는 척은 안 해요.', '동료가 머리 자른 걸 제일 먼저 알아채요.\n근데 아는 척은 안 해요.'),
 ('e4', '[impressed] 조별 과제가 산으로 가면, 결국 끌고 오는 건 인프제예요.', '조별 과제가 산으로 가면,\n결국 끌고 오는 건 인프제예요.'),
 ('e5', '[playful] 그런 인프제가 나한테 먼저 말을 많이 건다? 축하해요, 간택된 거예요.', '그런 인프제가 먼저 말을 많이 건다?\n축하해요, 간택된 거예요.'),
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
     'e1': beat(E, '출근', 'infj_standing_still_quiet_neutral', '회사 모드 켜짐', 'infj_n_switch_on', 0.3),
     'e2': beat(E, '다들: 친절하다~', ('girl_centered_hands_clasped_near', 'infj_standing_politely_with_hands'), '선은 있음', 'infj_n_polite_line', 0.5),
     'e3': beat(E, '동료 머리 자름', ('girl_waving_cheerfully_with_headphones', 'infj_n_notice_bulb'), '알아도 조용히', 'infj_gentle_soft_innocent_smile', 0.6),
     'e4': beat(E, '과제가 산으로', 'girl_surrounded_by_scribbled_spiral', '결국 끌고 옴', 'infj_n_pull_rope', 0.45),
     'e5': beat(E, '말을 많이 건다?', ('girl_head_tilted_to_the', 'infj_n_chatty'), '= 간택됨', ('girl_excitedly_holding_up_two', 'infj_very_sweet_innocent_smile'), 0.6),
    }
