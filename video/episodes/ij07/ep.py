# ij07 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  g1: 427 ★★
#  g2: J43 ★★★
#  g3: J46·450 ★★★
#  g4: 1114 ★★
#  g5: 1236 ★★
TITLE = ('인프제가 곁에 있으면', '생기는 일')
ENDNOTE = None
LINES = [
 ('g1', '[warm] 힘든 얘기를 하면, 긴 말 대신 "고생이 많다." 한마디를 건네요.', '힘든 얘기를 하면, 긴 말 대신\n"고생이 많다." 한마디를 건네요.'),
 ('g2', '[calm] 말의 내용뿐 아니라, 망설이는 틈이랑 말투까지 들어 줘요.', '말의 내용뿐 아니라,\n망설이는 틈이랑 말투까지 들어 줘요.'),
 ('g3', '[impressed] 내 장점을 나보다 먼저 찾아내고, 꿈 얘기를 하면 진지하게 응원해 줘요.', '내 장점을 나보다 먼저 찾아내고,\n꿈 얘기를 하면 진지하게 응원해 줘요.'),
 ('g4', '[cheerful] 계산 없이 다정해서, 옆에 있으면 어느새 말투가 닮아 가요.', '계산 없이 다정해서,\n옆에 있으면 어느새 말투가 닮아 가요.'),
 ('g5', '[warm] 인프제가 선생님이면, 반 아이들 한 명 한 명을 다 기억해요.', '인프제가 선생님이면,\n반 아이들 한 명 한 명을 다 기억해요.'),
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
     'g1': beat(E, '힘든 날', 'girl_hugging_a_pillow_tightly', '"고생이 많다"', 'infj_n_pat_shoulder', 0.45),
     'g2': beat(E, '말의 내용', 'infj_sitting_and_nodding_gently', '+ 망설임, 말투까지', 'infj_n_listen_ear', 0.4),
     'g3': beat(E, '내 장점, 나보다 먼저', ('girl_head_tilted_to_the', 'infj_n_finger_up'), '꿈은 진지하게 응원', 'infj_n_cheer_flag', 0.5),
     'g4': beat(E, '계산 없는 다정함', 'infj_very_sweet_innocent_smile', '말투가 옮음', ('infj_very_sweet_innocent_smile', 'girl_n_infj_soft_talk'), 0.45),
     'g5': beat(E, '인프제 선생님', 'infj_n_teacher', '한 명 한 명 기억', 'infj_hugging_a_big_soft', 0.4),
    }
