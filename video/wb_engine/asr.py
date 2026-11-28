# 사용: python3 asr.py <16k wav...> → 파일별 받아쓰기 한 줄 (오디오를 numpy로 읽어 넘김: PyAV 버전 문제 회피)
import sys, wave
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
for p in sys.argv[1:]:
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    seg, _ = m.transcribe(a, language='ko', vad_filter=True, beam_size=3)
    print(p, '|', ' '.join(s.text.strip() for s in seg), flush=True)
