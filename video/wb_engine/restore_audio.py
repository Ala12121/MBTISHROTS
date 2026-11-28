# 새 컨테이너에서: 저장소의 mp3로 렌더용 wav를 다시 만든다 (tts.py와 같은 처리)
# 사용: python3 restore_audio.py  (모든 에피소드) 또는 python3 restore_audio.py <에피소드 폴더...>
import glob, os, subprocess, sys
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'episodes')
eps = sys.argv[1:] or sorted({os.path.dirname(p) for p in glob.glob(f'{root}/**/ep.py', recursive=True)})
for ep in eps:
    for mp3 in glob.glob(os.path.join(ep, 'aud', '*.mp3')):
        k = mp3[:-4]
        if os.path.exists(k + '.wav'): continue
        subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',mp3,'-af','silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,atempo=1.3','-ar','44100','-ac','1',k + '.wav'], check=True)
        subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',k + '.wav','-ar','16000','-ac','1',k + '_16k.wav'], check=True)
    print('ok', ep)
