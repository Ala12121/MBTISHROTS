# 근거(research/istp_more_b.md is21): h1=1·2·3·4·5·6 ★★★ h2=3 ★(~대요) h3=9·10·11·12·13·8 ★★★(반대 2곳 있어 '잘') h4=7·2·14 ★★ h5=2·8 ★★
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
TITLE = ('잇팁이 혼자', '있을 때 생기는 일')
ENDNOTE = None
LINES = [
 ('h1', '[calm] "무슨 생각 해?" 물으면 "아무 생각 안 해." 그거, 진짜예요.', '"무슨 생각 해?" 물으면 "아무 생각 안 해."\n그거, 진짜예요.'),
 ('h2', '[playful] "멍때리면서 무슨 생각 해?" 이 질문을 이해 못 한대요. 멍때리는데 생각을 왜 해요?', '"멍때리면서 무슨 생각 해?" 이 질문을\n이해 못 한대요. 멍때리는데 생각을 왜 해요?'),
 ('h3', '[calm] 혼자 있어도 외로움을 잘 안 타요. 오히려 혼자일 때가 제일 편해요.', '혼자 있어도 외로움을 잘 안 타요.\n오히려 혼자일 때가 제일 편해요.'),
 ('h4', '[playful] 남들 눈엔 아무것도 안 하는 것 같지만, 영상 보고 게임하고 밥 먹느라 제일 바빠요.', '남들 눈엔 아무것도 안 하는 것 같지만,\n영상 보고 게임하고 밥 먹느라 제일 바빠요.'),
 ('h5', '[warm] 기분 안 좋은 날엔 연락 끄고 푹 자요. 다음 날엔 아무 일 없던 얼굴이에요.', '기분 안 좋은 날엔 연락 끄고 푹 자요.\n다음 날엔 아무 일 없던 얼굴이에요.'),
]
def pages(E):
    return {
     'h1': beat(E, '"무슨 생각 해?"', '진짜 아무 생각 없음', 'girl_head_tilted_to_the', 'istp_standing_staring_blankly_into', 0.5, rs=110),
     'h2': beat(E, '"멍때리며 무슨 생각?"', '질문이 이해 안 됨', 'girl_cupping_one_hand_beside', 'istp_standing_clueless_blank_expression', 0.5, ts=105, rs=115),
     'h3': beat(E, '혼자 있으면', '제일 편함', 'istp_sitting_cross_legged_calmly', 'istp_faint_satisfied_smile_eyes', 0.45),
     'h4': beat(E, '아무것도 안 하는 중?', '제일 바쁜 중', 'istp_lying_down_comfortably_on', 'istp_n_b_busy_lying', 0.5, ts=105),
     'h5': beat(E, '기분 안 좋은 날', '자고 나면 리셋', 'istp_lying_in_bed_under', 'istp_walking_happily_and_lightly', 0.5),
    }
