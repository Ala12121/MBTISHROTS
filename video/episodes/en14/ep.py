# 근거(research/entp_more_a.md): x1=en14-1★★★(연애 초반 텐션·불도저) x2=en14-2★(초반 연락 들쭉날쭉, 말하면 맞춰 줌→"~래요") x3=en14-3★★(오래되면 친구처럼 편한 연애) x4=en14-4★★(싸워도 이유+해결책 정리해서 말함) x5=en14-5★★(장난만 치다 가끔 정색하고 진심)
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
TITLE = ('연애 초반 엔팁', 'vs 1년 뒤 엔팁')
ENDNOTE = None
LINES = [
 ('x1', '[excited] 연애 초반 엔팁은, 텐션이 최고예요. 매일 새로운 데 가자, 이것도 해 보자.', '연애 초반 엔팁은, 텐션이 최고예요.\n매일 새로운 데 가자, 이것도 해 보자.'),
 ('x2', '[calm] 연락은 들쭉날쭉해도, 서운하다고 말하면 금방 맞춰 온대요.', '연락은 들쭉날쭉해도,\n서운하다고 말하면 금방 맞춰 온대요.'),
 ('x3', '[playful] 1년쯤 지나면, 애인이 베프가 돼요. 투닥투닥 장난치는 친구 같은 연애요.', '1년쯤 지나면, 애인이 베프가 돼요.\n투닥투닥 장난치는 친구 같은 연애요.'),
 ('x4', '[deadpan] 싸울 때도 달라요. 원인 분석에, 개선 방안까지. 거의 회의를 해요.', '싸울 때도 달라요. 원인 분석에,\n개선 방안까지. 거의 회의를 해요.'),
 ('x5', '[warm] 그리고 장난만 치던 사람이, 가끔 정색하고 말해요. "너 때문에 행복해."', '장난만 치던 사람이, 가끔 정색하고 말해요.\n"너 때문에 행복해."'),
]
def pages(E):
    return {
     'x1': beat(E, '연애 초반', '텐션 최고', 'entp_n_heart_eyes', 'entp_dashing_forward_fast_with', 0.35, rs=140),
     'x2': beat(E, '연락은 들쭉날쭉', '말하면 맞춰 옴', 'entp_n_garbage', 'entp_holding_a_smartphone_right', 0.45),
     'x3': beat(E, '1년 뒤', '애인 = 베프', 'girl_centered_cheerfully_pointing_up', None, 0.35, rs=140, two2=('entp_n_a_tease', 'girl_n_enfp_laugh')),
     'x4': beat(E, '싸울 때도', ['원인 분석', '+ 개선 방안'], 'girl_centered_sulking_with_puffed', 'entp_n_explain', 0.3, rs=115),
     'x5': beat(E, '장난만 치던 사람이', '"너 때문에 행복해"', 'entp_n_a_tease', 'entp_n_a_sincere', 0.4, ts=110, rs=115),
    }
