# en07 엔팁 머릿속 — 근거: h1=1002(머릿속 혼자 토론, 한쪽 논거 떨어지면 내 의견) / h2=87(떠오른 말 못 참음) / h3=1001(수다→후회→묵언→수다 4단 순환) / h4=7(궁금하면 밤새 검색) / h5=1027(남 문제엔 해결책 장인, 내 문제엔 안 씀)
TITLE = ('엔팁 머릿속', '들여다보기')
ENDNOTE = None
LINES = [
 ('h1', '[playful] 엔팁 머릿속엔 토론장이 있어요. 한쪽 논거가 떨어지면, 남은 쪽이 내 의견이 돼요.', '엔팁 머릿속엔 토론장이 있어요.\n한쪽 논거가 떨어지면, 남은 쪽이 내 의견.'),
 ('h2', '[playful] 떠오른 말은 못 참아요. 생각보다 입이 먼저 나가요.', '떠오른 말은 못 참아요.\n생각보다 입이 먼저 나가요.'),
 ('h3', '[deadpan] 그래서 수다 떨고, 후회하고, 묵언 수행하다가, 다시 수다. 무한 반복이에요.', '수다 떨고, 후회하고, 묵언 수행하다가,\n다시 수다. 무한 반복이에요.'),
 ('h4', '[calm] 궁금한 게 생기면, 새벽까지 검색하고요.', '궁금한 게 생기면,\n새벽까지 검색하고요.'),
 ('h5', '[deadpan] 남의 고민엔 해결책이 척척 나오는데, 정작 내 고민엔 안 써요.', '남의 고민엔 해결책이 척척 나오는데,\n정작 내 고민엔 안 써요.'),
]
def pages(E):
    R, G = E.RED, (110, 110, 120)
    return {
     'h1': [E.text_el('머릿속 토론 중', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('entp_n_debate', 540, 1230, E.B, 0.0, until=0.55),
            E.text_el('남은 쪽 = 내 의견', 540, 830, 120, 0.55, 0.56, R),
            E.img_el('entp_smug_know_it_all', 540, 1230, E.B, 0.55)],
     'h2': [E.text_el('떠오른 말', 540, 600, 130, 0.0, 0.01, G),
            E.img_el('entp_lips_pressed_tightly_shut', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('입이 먼저 나감', 540, 830, 135, 0.45, 0.46, R),
            E.img_el('entp_n_blurt', 540, 1230, E.B, 0.45)],
     'h3': [E.text_el('수다 → 후회', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('entp_holding_the_belly_and', 540, 1230, E.B, 0.0, until=0.3),
            E.img_el('entp_tired_with_dark_circles', 540, 1230, E.B, 0.3, until=0.55),
            E.text_el('→ 묵언 → 수다', 540, 830, 125, 0.55, 0.56, R),
            E.img_el('entp_lips_pressed_tightly_shut', 540, 1230, E.B, 0.55, until=0.75),
            E.img_el('entp_humming_happily_with_music', 540, 1230, E.B, 0.75)],
     'h4': [E.text_el('궁금한 거 발견', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('entp_leaning_forward_with_big', 540, 1230, E.B, 0.0, until=0.45),
            E.text_el('새벽까지 검색', 540, 830, 140, 0.45, 0.46, R),
            E.img_el('entp_n_night_search', 540, 1230, E.B, 0.45)],
     'h5': [E.text_el('남의 고민: 해결 장인', 540, 600, 110, 0.0, 0.01, G),
            E.img_el('entp_n_explain', 540, 1230, E.B, 0.0, until=0.5),
            E.text_el('내 고민: 방치', 540, 830, 140, 0.5, 0.51, R),
            E.img_el('entp_lying_limp_and_sprawled', 540, 1230, E.B, 0.5)],
    }
