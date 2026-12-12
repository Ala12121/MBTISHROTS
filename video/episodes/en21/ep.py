# 근거(research/entp_more_b.md en21): r1=1·2·3·4·5·6·7 ★★★ r2=2·4·8 ★★ r3=9·10·11 ★★ r4=12 ★(~대요) r5=1·6·13·14 ★★★
G = (110, 110, 120)
def beat(E, top, red, p1, p2, cut, ts=120, rs=125, two1=None, two2=None):
    """앞 회색 글씨+포즈1 → cut에서 빨간 글씨+포즈2. top/red는 문자열 또는 줄 목록."""
    els = []
    tops = top if isinstance(top, list) else [top]
    reds = red if isinstance(red, list) else [red]
    y = 600 - (len(tops) - 1) * ts * 0.55
    for t in tops:
        els.append(E.text_el(t, 540, y, ts, 0.0, 0.01, G)); y += ts * 1.1
    y = max(y + 60, 820 - (len(reds) - 1) * rs * 0.3)
    for t in reds:
        els.append(E.text_el(t, 540, y, rs, cut, cut + 0.01, E.RED)); y += rs * 1.05
    if two1:   # 두 명: (왼쪽 포즈, 오른쪽 포즈)
        els.append(E.img_el(two1[0], 300, 1220, E.S, 0.0, until=cut if two2 else None))
        els.append(E.img_el(two1[1], 790, 1220, E.S, 0.0, until=cut if two2 else None))
    else:
        els.append(E.img_el(p1, 540, 1230, E.B, 0.0, until=cut))
    if two2:
        els.append(E.img_el(two2[0], 300, 1220, E.S, cut))
        els.append(E.img_el(two2[1], 790, 1220, E.S, cut))
    elif p2:
        els.append(E.img_el(p2, 540, 1230, E.B, cut))
    return els
def myth(E, wrong, right, p1, p2, cut, ws=115, rs=125):
    return [E.text_el('[오해]', 540, 545, 75, 0.0, 0.01, G), E.text_el(wrong, 540, 645, ws, 0.0, 0.01, G),
            E.img_el(p1, 540, 1230, E.B, 0.0, until=cut),
            E.text_el('[진짜]', 540, 775, 75, cut, cut + 0.01, E.RED), E.text_el(right, 540, 880, rs, cut, cut + 0.01, E.RED),
            E.img_el(p2, 540, 1230, E.B, cut)]
TITLE = ('엔팁이 혼자', '있을 때 생기는 일')
ENDNOTE = None
LINES = [
 ('r1', '[surprised] 밖에선 제일 시끄러운 엔팁, 사실 집에 혼자 있는 걸 엄청 좋아해요.', '밖에선 제일 시끄러운 엔팁,\n사실 집에 혼자 있는 걸 엄청 좋아해요.'),
 ('r2', '[playful] 근데 가만히 쉬진 않아요. 혼자서도 이것저것 벌이느라 바빠요.', '근데 가만히 쉬진 않아요.\n혼자서도 이것저것 벌이느라 바빠요.'),
 ('r3', '[playful] 혼잣말도 많아요. 기분 좋은 날엔 더 많아지고요.', '혼잣말도 많아요.\n기분 좋은 날엔 더 많아지고요.'),
 ('r4', '[playful] 방에서 혼자 성대모사를 연습하다가, 혼자 빵 터지기도 한대요.', '방에서 혼자 성대모사를 연습하다가,\n혼자 빵 터지기도 한대요.'),
 ('r5', '[cheerful] 혼밥, 혼자 여행도 거뜬해요. 혼자 고깃집도 잘 가요.', '혼밥, 혼자 여행도 거뜬해요.\n혼자 고깃집도 잘 가요.'),
]
def pages(E):
    return {
     'r1': beat(E, '밖에선 시끄러움', '집이 최고', 'entp_n_mic', 'entp_leaning_back_relaxed_holding', 0.45),
     'r2': beat(E, '혼자 쉬는 중?', '일 벌이는 중', 'entp_lying_limp_and_sprawled', 'entp_n_b_busy_home', 0.4),
     'r3': beat(E, '혼잣말', '기분 좋으면 두 배', 'entp_humming_happily_with_music', 'entp_n_b_mumble', 0.4),
     'r4': beat(E, '혼자 성대모사', '혼자 빵 터짐', 'entp_n_b_mimic', 'entp_holding_the_belly_and', 0.55),
     'r5': beat(E, '혼밥, 혼여행', '혼자 고깃집도 OK', 'entp_sitting_alone_on_the', 'entp_n_b_solo_bbq', 0.5, rs=115),
    }
