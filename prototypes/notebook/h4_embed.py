import hashlib, time
from pathlib import Path
import numpy as np
import essentia.standard as es

CACHE_DIR = Path("cache_03")
MODEL = CACHE_DIR / "models" / "discogs-effnet-bs64-1.pb"
d = np.load(CACHE_DIR / "emb.npz", allow_pickle=True)
paths = [str(p) for p in d["paths"]]

def cache_key(p):
    return hashlib.sha1(f"{p}|{Path(p).stat().st_size}".encode()).hexdigest()

effnet = es.TensorflowPredictEffnetDiscogs(graphFilename=str(MODEL), output="PartitionedCall:1")
out, t0 = {}, time.time()
for k, p in enumerate(paths, 1):
    wav = CACHE_DIR / "snippets" / f"{cache_key(p)}.wav"
    a = es.MonoLoader(filename=str(wav), sampleRate=16000, resampleQuality=4)()
    out[p] = effnet(a).mean(axis=0)
    print(f"{k}/{len(paths)}  {time.time() - t0:.0f}s", flush=True)
np.savez(CACHE_DIR / "effnet.npz", paths=np.array(list(out)), emb=np.stack(list(out.values())))
print("saved", CACHE_DIR / "effnet.npz")