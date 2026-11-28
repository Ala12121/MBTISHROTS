# 사용: python3 tts.py <에피소드 폴더> [키...] — Han(일레븐랩스 v4) + 감정 표시 + 1.3배속
import json, os, subprocess, sys, urllib.request, urllib.error, importlib.util
EP_DIR = os.path.abspath(sys.argv[1])
spec = importlib.util.spec_from_file_location('ep', os.path.join(EP_DIR, 'ep.py')); EP = importlib.util.module_from_spec(spec); spec.loader.exec_module(EP)
VID = '8jHHF8rMqMlg8if2mOUe'; key = os.environ['ELEVENLABS_API_KEY']
VS = dict(stability=0.35, similarity_boost=0.75, style=0.6, use_speaker_boost=True)
VS = {**VS, **getattr(EP, 'VOICE', {})}  # 에피소드별 목소리 설정(ENFP 편은 감정 폭을 줄임)
aud = os.path.join(EP_DIR, 'aud'); os.makedirs(aud, exist_ok=True)
ONLY = set(sys.argv[2:])
out = json.load(open(f'{aud}/dur.json')) if ONLY and os.path.exists(f'{aud}/dur.json') else {}
for k, text, _ in EP.LINES:
    if ONLY and k not in ONLY: continue
    body = json.dumps(dict(text=text, model_id='eleven_v4', voice_settings=VS, language_code='ko')).encode()
    r = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VID}?output_format=mp3_44100_128', data=body, headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    import time
    for att in range(6):
        try: data = urllib.request.urlopen(r, timeout=120).read(); break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and att < 5: time.sleep(10 * (att + 1)); continue
            print('ERR', k, e.code, e.read()[:300]); sys.exit(1)
        except Exception as e:
            if att < 5: time.sleep(10 * (att + 1)); continue
            raise
    open(f'{aud}/{k}.mp3', 'wb').write(data)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'{aud}/{k}.mp3','-af','silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,atempo=1.3','-ar','44100','-ac','1',f'{aud}/{k}.wav'],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'{aud}/{k}.wav','-ar','16000','-ac','1',f'{aud}/{k}_16k.wav'],check=True)
    out[k] = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{aud}/{k}.wav']))
    print(k, round(out[k], 2), flush=True)
json.dump(out, open(f'{aud}/dur.json', 'w')); print('total speech', round(sum(out.values()), 1))
