# 화이트보드 쇼츠 에피소드 만들기 — 공통 지침 (2026-11-27)

## 형식 (이미 확정, 바꾸지 말 것)
- 낙서 캐릭터 화이트보드 쇼츠. 1080×1920, 감자꽃 글씨 보드, 컷 방식(글씨·그림이 통째로 나타남, 확대·흔들림 없음), 효과음 없음.
- 목소리: 일레븐랩스 Han(여성 내레이션), 감정 표시([playful] [warm] [calm] [serious] [impressed] [surprised] [excited] [cheerful] [deadpan]) + 1.3배속. 캐릭터는 말하지 않는다.
- **편당 5줄, 20초 안팎**(한 줄 음성 약 2.5~5초). 첫 줄이 훅. **댓글 유도 문장 금지**("댓글로", "어느 쪽이에요?", "태그해" 등). 마지막 줄은 반전·펀치라인. 필요하면 ENDNOTE에 작은 엔딩 글씨 한 줄.
- 페이지마다 "대사 → 반응" 두 박자: 앞 글씨(회색) + 캐릭터 → 뒤 빨간 글씨 + 다른 포즈로 교체(until 사용). 캐릭터가 화면에 없는 시간이 없게.
- 자막은 자연스러운 끊김에서 손으로 \n 한 번(두 줄). 한 줄이 너무 길면 안 됨(자동 축소되지만 32자 안쪽 권장).
- 보드 글씨는 짧게(한 줄 10자 안팎, 크기 100~170). 감자꽃 글씨에서 영문 I는 숫자 1처럼 보이니 보드엔 피할 것("내향인" 등으로).

## 엔진
- 폴더: `/home/user/video/wb_engine` — `tts.py`(음성), `wb.py`(렌더), `asr.py`(받아쓰기 확인).
- 에피소드 폴더 `/home/user/video/episodes/<코드>/ep.py`. 예시: `/home/user/video/episodes/_test/ep.py`.
- ep.py 구조:
  - `TITLE = ('1줄(흰)', '2줄(노랑)')`, `ENDNOTE = None 또는 '작은 글씨'`, ENFP 편만 `VOICE = dict(stability=0.55, style=0.35)`.
  - `LINES = [(키, '[감정] 음성 문장', '자막 1줄\n자막 2줄'), ...]` 키는 편마다 고유(예: 'a1'~'a5').
  - `def pages(E): return {키: [요소...]}` — 요소: `E.text_el(글, x, y, 크기, t0, t1, 색)`, `E.img_el(포즈이름, x, y, (가로,세로) 또는 E.B/E.S, t0, until=비율)`, `E.stroke_el(점들, t0, t1)`, `E.arrow(x0,y0,x1,y1,t0,t1)`, `E.underline_text(...)`, `E.circle_text(...)`. 시간은 그 줄 음성 길이에 대한 비율(0~1). 색: `E.RED`, 회색 `(110,110,120)`, 기본 검정.
  - 자리: 위 글씨 y≈545~650, 빨간 글씨 y≈775~880, 캐릭터 한 명 (540,1230) 크기 E.B=(430,430), 두 명이면 (300,1220)/(790,1220) 크기 E.S=(360,380). 제목 띠 120~330, 자막 1470~ 이라 그 사이에.
  - "오해 vs 진짜" 페이지는 `[오해]`(회색, y545, 75) + 오해 글(y645, 115) → `[진짜]`(빨강, y775, 75) + 진짜 글(y880, 130).
- 순서: `cd /home/user/video/wb_engine && python3 tts.py ../episodes/<코드>` → `python3 asr.py ../episodes/<코드>/aud/*_16k.wav`로 읽기 확인(유형 이름은 "MFP·NTV"처럼 영문으로 받아 적혀도 정상, 다른 낱말이 틀리면 그 줄만 `python3 tts.py ../episodes/<코드> 키`로 다시) → `python3 wb.py ../episodes/<코드> beats`로 `beats.png` 확인(글씨 겹침·캐릭터 빈 화면 없는지 눈으로 봄) → `python3 wb.py ../episodes/<코드>`로 `out.mp4`.

## 포즈
- 포즈 이미지는 `/home/user/video/wb_assets_hd/<이름>.png`. 목록과 원래 프롬프트: `/home/user/video/wb_assets_hd/pose_catalog.tsv`. 한눈에 보는 시트: `/home/user/recover/sheet_<istp|girl|entp|infj|enfp>.jpg`(시트의 이름은 28자에서 잘려 있으니 정확한 이름은 tsv에서). `misc_`·`istp_x*`·`istp_use_the_exact*`·`same_minimal*` 등 여러 캐릭터가 한 장에 있는 시안 이미지는 쓰지 말 것.
- 없는 포즈는 Higgsfield로 새로 뽑는다(편당 새 포즈 4개 안팎까지): `mcp__Higgsfield__generate_image_batch`(최대 12개씩, model `gpt_image_2_5`, quality `medium`, resolution `2k`, aspect_ratio `1:1`, medias `[{value:<참조 media id>, role:'image_references'}]`) → `mcp__Higgsfield__jobs_wait`로 기다림 → 결과 url을 curl로 `/home/user/video/wb_assets_hd/raw_<새이름>.png`에 받기 → 자르기: `python3 /home/user/video/wb_engine/crop.py <새이름>`. 새 이름은 `<유형>_n_<짧은영단어>`(예: `istp_n_cook_cake`)로 겹치지 않게.
- 참조 media id: ISTP `5a153563-8243-444c-8202-dddbf3d76327`, 리본 여캐 `35803a3a-6b78-4dee-a6ee-797b26e5a08f`, ENTP `75d5f483-c646-46ff-a084-56478e46931c`, INFJ `633f1bbc-dc0c-471a-b0d2-ac87b2d1db36`, ENFP `026450be-6042-402b-a19d-d8ba337d64eb`.
- 프롬프트 틀: `The exact same <hooded ISTP blob / bow girl blob / hooded ENTP blob / INFJ blob (light lavender hoodie) / ENFP blob (soft orange hood, white body, small sprout on top of the hood)> character and line style as the reference, alone, centered, full body, <동작·표정>, bold crooked "<유형>" on the forehead. Clean confident black line art, consistent line weight, <색 규칙: ISTP 연회색 후드만 / 여캐 분홍 리본만 / ENTP 흑백 / INFJ 연보라 후드티 / ENFP 주황 후드>, pure white background, no shadow, no readable text, generous white margin.` INFJ 웃는 얼굴은 기본이 비뚜름한 웃음이라 "eyes closed as happy curves, not smirking"을 넣어야 바뀐다.
- 새로 뽑은 포즈는 crop 뒤 꼭 눈으로 확인(이상하면 한 번 다시 뽑기).

## 내용 규칙 (반드시)
- 그 유형 한 가지의 특징만. 유형끼리 비교·궁합 X.
- 쓰지 않는 소재: 외도·거짓말·조종 엮기, 소시오패스·공감 능력 없음·쿨찐·회피형 같은 낙인 단어, 성별 일반화("남자 ○○"), ADHD·우울 등 정신건강, 지능·연봉 비교, 정치, 연예인 MBTI.
- 16Personalities 별명·문장 금지. 다른 사이트 문장을 그대로 옮기지 말고 새로 쓸 것(짤 문구 그대로 금지).
- 근거가 1곳(★)인 소재는 "~래요/~대요"로. 의견이 갈리는 소재는 단정하지 말고 "엔프피들끼리도 갈려요" 정도로.
- 놀리는 톤은 애정 있게까지만. 칭찬형 회차를 섞는다.
- ep.py 맨 위 주석에 각 줄의 근거 번호(지시에 적힌 번호)를 남긴다.

## 끝나면
- `/home/user/video/final_new/<유형>/<번호 2자리>_<제목>.mp4`로 복사(제목은 TITLE 두 줄을 이어 붙인 것, 파일명에 못 쓰는 문자 빼고).
- 답으로: 만든 편 목록(제목·길이), 새로 뽑은 포즈 수, 받아쓰기에서 고친 줄, 남은 문제.
