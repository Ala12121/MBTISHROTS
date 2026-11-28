# en06 엔팁에 대한 오해 2 — 근거: m1=1021(자기가 나쁜 사람인 줄 아는 착한 사람 ★★, 훅) / m2=416("또라이"는 칭찬) / m3=106·434(설명만 되면 바로 인정) / m4=822(평판 그대로 안 믿고 직접 겪어 봄) / m5=1003(센 상대 만나면 신남)
TITLE = ('엔팁에 대한 오해', '두 번째')
ENDNOTE = None
LINES = [
 ('m1', '[playful] 엔팁은 자기가 나쁜 사람인 줄 아는, 착한 사람이래요.', '엔팁은 자기가 나쁜 사람인 줄 아는,\n착한 사람이래요.'),
 ('m2', '[playful] "또라이"라는 말, 엔팁한텐 욕이 아니라 칭찬이에요.', '"또라이"라는 말,\n엔팁한텐 욕이 아니라 칭찬이에요.'),
 ('m3', '[calm] 고집 세 보여도, 설명만 되면 바로 "아, 그렇네" 해요.', '고집 세 보여도,\n설명만 되면 바로 "아, 그렇네" 해요.'),
 ('m4', '[calm] 누가 "그 사람 별로래" 해도, 직접 겪어 보고 판단해요.', '누가 "그 사람 별로래" 해도,\n직접 겪어 보고 판단해요.'),
 ('m5', '[excited] 그리고 자기보다 센 사람을 만나면, 기죽기는커녕 눈이 반짝여요.', '자기보다 센 사람을 만나면,\n기죽기는커녕 눈이 반짝여요.'),
]
def pages(E):
    R, G = E.RED, (110, 110, 120)
    def om(a, b, pa, pb, s=0.45):
        return [E.text_el('[오해]', 540, 545, 75, 0.0, 0.01, G), E.text_el(a, 540, 645, 115, 0.0, 0.01, G),
                E.img_el(pa, 540, 1230, E.B, 0.0, until=s),
                E.text_el('[진짜]', 540, 775, 75, s, s + 0.01, R), E.text_el(b, 540, 880, 130, s, s + 0.01, R),
                E.img_el(pb, 540, 1230, E.B, s)]
    return {
     'm1': [E.text_el('"난 나쁜 사람"', 540, 600, 125, 0.0, 0.01, G),
            E.img_el('entp_smug_know_it_all', 540, 1230, E.B, 0.0, until=0.55),
            E.text_el('사실 착한 사람', 540, 830, 135, 0.55, 0.56, R),
            E.img_el('entp_n_halo', 540, 1230, E.B, 0.55)],
     'm2': om('"또라이" = 욕', '"또라이" = 칭찬', 'girl_fanning_herself_with_one', 'entp_both_arms_raised_in'),
     'm3': om('고집불통', '설명되면 바로 인정', 'entp_arms_crossed_tightly_stubborn', 'entp_n_thumbsup', 0.4),
     'm4': [E.text_el('"그 사람 별로래"', 540, 600, 120, 0.0, 0.01, G),
            E.img_el('girl_cupping_one_hand_beside', 300, 1220, E.S, 0.0),
            E.text_el('직접 겪어 봄', 540, 830, 140, 0.45, 0.46, R),
            E.img_el('entp_stepping_forward_boldly_with', 790, 1220, E.S, 0.45)],
     'm5': om('센 상대 = 기죽음', '오히려 신남', 'entp_frozen_stiff_like_a', 'entp_leaning_forward_with_big', 0.5),
    }
