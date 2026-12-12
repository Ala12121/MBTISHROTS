# 근거(research/entp_more_b.md en24): s1=1·2·3 ★★ s2=4·2·5·6 ★★★ s3=7 ★(~래요) s4=8 ★(~대요) s5=s1·s4에서 나온 펀치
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
TITLE = ('엔팁 쇼핑 특', '장바구니 편')
ENDNOTE = None
LINES = [
 ('s1', '[playful] 엔팁 장바구니는 늘 꽉 차 있어요. 결제는 귀찮아서 미루고요.', '엔팁 장바구니는 늘 꽉 차 있어요.\n결제는 귀찮아서 미루고요.'),
 ('s2', '[cheerful] 근데 "살까 말까" 고민될 땐요? 대부분 사요.', '근데 "살까 말까" 고민될 땐요?\n대부분 사요.'),
 ('s3', '[calm] 본인은 늘 합리적인 소비래요. 돈보다 얻는 경험이 더 크다나요.', '본인은 늘 합리적인 소비래요.\n돈보다 얻는 경험이 더 크다나요.'),
 ('s4', '[surprised] 반대로 할인엔 진심이에요. 쿠폰 하나 때문에 직접 포장하러 가기도 한대요.', '반대로 할인엔 진심이에요. 쿠폰 하나 때문에\n직접 포장하러 가기도 한대요.'),
 ('s5', '[deadpan] 그렇게 아낀 돈으로요? 다시 장바구니를 채워요.', '그렇게 아낀 돈으로요?\n다시 장바구니를 채워요.'),
]
def pages(E):
    return {
     's1': beat(E, '장바구니', '늘 꽉 참', 'entp_hunched_over_a_smartphone', 'entp_n_b_cart_full', 0.4),
     's2': beat(E, '"살까 말까?"', '산다', 'entp_n_debate', 'entp_stepping_forward_boldly_with', 0.55, rs=160),
     's3': beat(E, '합리적 소비', '경험이 남으니까', 'entp_smug_know_it_all', 'entp_n_gadget', 0.4, rs=115),
     's4': beat(E, '할인 앞에선', '쿠폰 들고 출동', 'entp_holding_a_smartphone_right', 'entp_n_b_coupon', 0.35, rs=115),
     's5': beat(E, '아낀 돈으로', '또 장바구니', 'entp_n_b_coupon', 'entp_n_b_cart_full', 0.45),
    }
