# ij09 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  i1: J23 ★★★
#  i2: 439 ★★★
#  i3: 1202 ★★★
#  i4: 1231 ★★★
#  i5: 1230 ★★★
TITLE = ('인프제에 대한 오해', '두 번째')
ENDNOTE = None
LINES = [
 ('i1', '[playful] 처음 보면 외향인 같다는 말, 자주 들어요. 근데 집에 가면 혼자 충전이 꼭 필요해요.', '처음 보면 외향인 같다는 말, 자주 들어요.\n근데 집에 가면 혼자 충전이 꼭 필요해요.'),
 ('i2', '[calm] 사람한테 관심이 많아 보이죠? 사실은 예의가 발라서 친절한 거예요.', '사람한테 관심이 많아 보이죠?\n사실은 예의가 발라서 친절한 거예요.'),
 ('i3', '[deadpan] 금방 빠지는 사람 같다고요? 금사빠는 아니에요. 다만 안 맞는 점이 보이면, 금방 식어요.', '금방 빠지는 사람 같다고요? 금사빠는 아니에요.\n다만 안 맞는 점이 보이면, 금방 식어요.'),
 ('i4', '[impressed] 겉은 말랑한데 속은 단단해요. 그리고 가장 안쪽은, 또 여려요.', '겉은 말랑한데 속은 단단해요.\n그리고 가장 안쪽은, 또 여려요.'),
 ('i5', '[playful] 그리고 나이 들수록 편해져요. 이십 대엔 바라는 게 백 개였는데, 지금은 네 개래요.', '나이 들수록 편해져요. 20대엔 바라는 게\n100개였는데, 지금은 4개래요.'),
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
     'i1': myth(E, '외향인 같음', 'infj_n_chatty', '혼자 충전 필수', 'infj_n_charging', 0.45),
     'i2': myth(E, '모두에게 관심', 'infj_gentle_soft_innocent_smile', '예의라서 친절', 'infj_standing_politely_with_hands', 0.45),
     'i3': myth(E, '금사빠', 'infj_charging_forward_determinedly_holding', '안 맞으면 금방 식음', 'infj_n_heart_ice', 0.4),
     'i4': beat(E, '겉 말랑, 속 단단', 'infj_arms_crossed_firmly_calm', '가장 안쪽은 여림', 'infj_hugging_a_big_soft', 0.55),
     'i5': beat(E, '20대: 바라는 거 100개', 'infj_standing_still_with_a', '지금: 4개', 'infj_n_four_fingers', 0.62),
    }
