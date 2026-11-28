# 근거: o1=880(팩폭 장인 아님, 소용없으면 말 안 함) o2=1011(관심 없음 아님, 질투는 숨김) o3=1027(차가움 아님, 동물 앞 무장해제) o4=811(사람 싫어함 아님, 일보다 사람이 힘듦) o5=1003(무심 아님, 말 끝나기 전에 이미 함)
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
TITLE = ('잇팁에 대한 오해', '두 번째')
ENDNOTE = None
LINES = [
 ('o1', '[playful] 잇팁이 팩폭 장인이라고요? 오히려 소용없다 싶으면 아무 말도 안 해요.', '잇팁이 팩폭 장인이라고요? 오히려\n소용없다 싶으면 아무 말도 안 해요.'),
 ('o2', '[playful] 관심 없어 보여도, 질투는 해요. 꽁꽁 숨기는 것뿐이에요.', '관심 없어 보여도, 질투는 해요.\n꽁꽁 숨기는 것뿐이에요.'),
 ('o3', '[warm] 차가워 보이죠? 강아지 앞에선 바로 무장해제예요.', '차가워 보이죠?\n강아지 앞에선 바로 무장해제예요.'),
 ('o4', '[calm] 사람을 싫어하는 게 아니라, 사람 상대하는 게 일보다 힘든 거예요.', '사람을 싫어하는 게 아니라,\n사람 상대하는 게 일보다 힘든 거예요.'),
 ('o5', '[impressed] 무심하다고요? 부탁하는 말이 끝나기도 전에, 이미 하고 있는걸요.', '무심하다고요? 부탁하는 말이\n끝나기도 전에, 이미 하고 있는걸요.'),
]
def pages(E):
    return {
     'o1': myth(E, '팩폭 장인', '소용없으면 말 안 함', 'istp_annoyed_flat_squinting_eyes', 'istp_waving_one_hand_dismissively', 0.4, rs=110),
     'o2': myth(E, '관심 없음', '질투를 숨길 뿐', 'istp_standing_staring_blankly_into', 'istp_head_and_small_shoulders3', 0.45),
     'o3': myth(E, '차가움', '강아지 앞 무장해제', 'istp_crossing_both_arms_in', 'istp_n_puppy', 0.4, rs=115),
     'o4': myth(E, '사람 싫어함', '사람이 일보다 힘듦', 'istp_centered_turning_his_body', 'istp_lying_face_down_flat', 0.4, rs=115),
     'o5': myth(E, '무심함', '이미 하는 중', 'istp_standing_centered_hands_in', 'istp_n_dishes', 0.4),
    }
