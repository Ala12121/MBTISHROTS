# ij01 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  a1: 1201 ★★★
#  a2: 1249 ★★★
#  a3: 1252 ★★
#  a4: 1256 ★★
#  a5: 1206 ★★★
TITLE = ('인프제가 썸 탈 때', '보이는 신호 5')
ENDNOTE = '(본인은 티 안 나는 줄 알아요)'
LINES = [
 ('a1', '[playful] 인프제는 좋아하면 오히려 딱딱해져요. 그 사람 앞에서만 갑자기 사무적이 되거든요.', '좋아하면 오히려 딱딱해져요.\n그 사람 앞에서만 갑자기 사무적이 되거든요.'),
 ('a2', '[warm] 듣기만 하던 인프제가, 자기 얘기를 꺼내기 시작했다면? 마음을 연 거예요.', '듣기만 하던 인프제가 자기 얘기를 꺼낸다면?\n마음을 연 거예요.'),
 ('a3', '[cheerful] 맛있는 게 생기면, 제일 먼저 나한테 가져와요.', '맛있는 게 생기면,\n제일 먼저 나한테 가져와요.'),
 ('a4', '[surprised] 계획대로 사는 인프제가, 계획을 깨고 나를 만나러 나왔다? 꽤 큰 신호예요.', '계획대로 사는 인프제가 계획을 깨고 나왔다?\n꽤 큰 신호예요.'),
 ('a5', '[playful] 친구랑은 네 시간이면 방전인데, 그 사람이랑은 여덟 시간도 멀쩡해요.', '친구랑은 네 시간이면 방전인데,\n그 사람이랑은 여덟 시간도 멀쩡해요.'),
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
     'a1': beat(E, '좋아하는 사람 앞', 'infj_peeking_sideways_with_only', '갑자기 사무적', 'infj_n_robot_stiff', 0.45),
     'a2': beat(E, '듣기만 하던 인프제', ('infj_sitting_and_nodding_gently', 'girl_centered_cheerfully_pointing_up'), '자기 얘기 = 마음 열림', ('infj_n_talk_open', 'girl_centered_hands_clasped_near'), 0.4),
     'a3': beat(E, '맛있는 게 생기면', 'infj_touched_and_happy_both', '1순위로 나한테', ('infj_n_offer_snack', 'girl_centered_hands_clasped_near'), 0.42),
     'a4': beat(E, '계획 철저', 'infj_holding_a_clipboard_and', '계획 깨고 나옴!', 'infj_n_skip_plan', 0.35),
     'a5': beat(E, '친구랑 4시간: 방전', 'infj_sitting_with_a_small', '그 사람: 8시간 멀쩡', 'infj_n_full_battery', 0.48),
    }
