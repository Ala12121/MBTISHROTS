# ij10 INFJ 신작 — 근거(INFJ 조사 노트 번호)
#  j1: 606 ★★
#  j2: 1310 ★★
#  j3: 625 ★★
#  j4: 1110 ★★★(해외)
#  j5: 1307 ★
TITLE = ('인프제 머릿속', '들여다보기')
ENDNOTE = None
LINES = [
 ('j1', '[playful] 인프제는 머릿속에서 말싸움을 끝까지 해요. 그리고 꼭 이기고 나와요.', '머릿속에서 말싸움을 끝까지 해요.\n그리고 꼭 이기고 나와요.'),
 ('j2', '[cheerful] 엉뚱한 충동도 많은데, 혼자선 안 해요. 같이 해 줄 사람이 생기면, 그때 해요.', '엉뚱한 충동도 많은데, 혼자선 안 해요.\n같이 해 줄 사람이 생기면, 그때 해요.'),
 ('j3', '[deadpan] 결론은 맞는데, 어떻게 알았냐고 물으면 설명을 못 해요.', '결론은 맞는데, 어떻게 알았냐고 물으면\n설명을 못 해요.'),
 ('j4', '[serious] 문제 되기 전에 미리 말해 두면, 몇 달 뒤에 다들 묻는대요. "어떻게 알았어?"', '문제 되기 전에 미리 말해 두면,\n몇 달 뒤에 다들 묻는대요. "어떻게 알았어?"'),
 ('j5', '[playful] 그래서 말끝에 "내 생각엔"을 붙인대요. 사실 거의 확신인데도요.', '그래서 말끝에 "내 생각엔…"을 붙인대요.\n사실 거의 확신인데도요.'),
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
     'j1': beat(E, '머릿속 말싸움', 'infj_standing_with_an_expressionless', '이기고 나옴', 'infj_n_inner_trophy', 0.58),
     'j2': beat(E, '엉뚱한 충동 많음', 'infj_n_idea_spark', '같이면 실행!', ('infj_n_jump', 'girl_excitedly_holding_up_two'), 0.5),
     'j3': beat(E, '결론: 맞음', 'infj_holding_a_clipboard_and', '이유: 그냥…?', 'infj_n_shrug', 0.35),
     'j4': beat(E, '"이거 문제 될 듯"', 'infj_wagging_one_finger_while', '몇 달 뒤: 어떻게 알았어?', ('girl_head_tilted_to_the', 'infj_awkward_stiff_smile_with'), 0.5),
     'j5': beat(E, '"내 생각엔…"', 'infj_n_finger_up', '(사실 확신)', 'infj_arms_crossed_firmly_calm', 0.55),
    }
