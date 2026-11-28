# MBTI 쇼츠 (엔팁·잇팁·인프제·엔프피) 작업 저장소

알라의 MBTI 유튜브 쇼츠 채널 작업물. 낙서 캐릭터 화이트보드 형식(감자꽃 글씨 + Han 목소리).

## 폴더
| 경로 | 내용 |
| --- | --- |
| `video/wb_engine/` | 영상 엔진: `wb.py`(렌더), `tts.py`(일레븐랩스 Han 음성, 1.3배속), `asr.py`(받아쓰기 확인), `crop.py`(포즈 여백 자르기), `restore_audio.py`(mp3→wav 복원), 글꼴 |
| `video/EPISODE_BRIEF.md` | 에피소드 만드는 법·형식·내용 규칙(필독) |
| `video/wb_assets_hd/` | 캐릭터 포즈(800px로 줄인 것) + `pose_catalog.tsv`(이름·날짜·Higgsfield job id·프롬프트). 원본 고해상도는 Higgsfield 기록에서 job id로 다시 받을 수 있음 |
| `video/episodes/` | 에피소드 대본 `ep.py` + 음성 mp3·길이(`dur.json`). ISTP `is01~10`, ENTP `en01~10`, INFJ `ij01~10`, ENFP `ENFP/ep01~10` |
| `video/final/` | 완성 영상(유형별 10편, 2026-11-27) |

## 새 컨테이너에서 이어서 작업하기
```bash
git clone https://github.com/Ala12121/mbtishrots /home/user/mbtishrots
ln -s /home/user/mbtishrots/video /home/user/video        # 엔진이 /home/user/video 경로를 씀
apt-get install -y fonts-nanum fonts-nanum-extra           # 나눔스퀘어(제목·자막)
pip install faster-whisper scipy                           # 받아쓰기 확인용
python3 /home/user/video/wb_engine/restore_audio.py        # 렌더용 wav 복원
cd /home/user/video/wb_engine && python3 wb.py ../episodes/is01   # 다시 렌더
```
음성을 새로 만들려면 환경 변수 `ELEVENLABS_API_KEY`가 필요하다.

## 아직 저장소에 없는 것
- 조사 노트·통합표(`istp_summary.md`, `entp_summary.md`, `infj_summary.md`, `enfp_summary.md` 등)와 이전 영상(잇팁 W-1~16, 엔팁 E-W1~5, 인프제·엔프피 4편씩): 2026-11-27 컨테이너 교체 때 사라짐. 알라가 받아 둔 파일을 다시 올리면 `research/`, `video/final_old/`에 넣는다.
