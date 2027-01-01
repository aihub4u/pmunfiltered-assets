"""Hinglish voiceover via Sarvam, plus mixing it into a rendered Reel.

Write VO lines the way Sarvam recommends for Hinglish: Hindi words in Devanagari, English words in English script,
e.g. "Client का सबसे खतरनाक message आया है!" Use "!" and "..." for energy and pauses.

Engines (env VOICE_ENGINE):
  clone  (default) - your cloned voice: POST /voices/clone with voice_id; supports pace only
  stock            - Bulbul v3 stock voice: POST /text-to-speech with speaker, pace, temperature (expressiveness)
Env: VOICE_PACE (default 1.12), VOICE_SPEAKER (stock, default "shubh"), VOICE_TEMPERATURE (stock, default 0.8).

Key: env SARVAM_API_KEY, or the first line of SARVAM_KEY_FILE
(default ../../pmunfiltered-private/sarvam_key.txt). Never commit the key to this public repo.
Dry run without the API: VOICE_DRY_RUN=1 makes a quiet tone per line.
"""
import base64, json, os, subprocess, tempfile, urllib.error, urllib.request, wave
import numpy as np

CLONE_API = "https://api.sarvam.ai/voices/clone"
TTS_API = "https://api.sarvam.ai/text-to-speech"
VOICE_ID = "svc-535dfe7e-e5ff-4c78-a945-50ad7b6f9c4a"
LANG = "hi-IN"
SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))


def cfg():
    return {"engine": os.environ.get("VOICE_ENGINE", "stock"), "pace": float(os.environ.get("VOICE_PACE", "1.15")),
            "speaker": os.environ.get("VOICE_SPEAKER", "shubh"), "temperature": float(os.environ.get("VOICE_TEMPERATURE", "0.9"))}


def _key():
    k = os.environ.get("SARVAM_API_KEY")
    if k:
        return k.strip()
    f = os.environ.get("SARVAM_KEY_FILE", os.path.join(HERE, "..", "..", "pmunfiltered-private", "sarvam_key.txt"))
    if os.path.exists(f):
        return open(f).readline().strip()
    raise SystemExit("Sarvam key not found: set SARVAM_API_KEY or clone the private repo next to this one")


def _multipart(fields):
    b = "----pmu" + os.urandom(8).hex()
    body = b"".join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in fields.items())
    return body + f"--{b}--\r\n".encode(), f"multipart/form-data; boundary={b}"


def _post(url, body, ctype):
    req = urllib.request.Request(url, data=body, method="POST", headers={"api-subscription-key": _key(), "Content-Type": ctype})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Sarvam HTTP {e.code}: {e.read().decode(errors='replace')[:500]}")


def _read_wav(path):
    with wave.open(path) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def _to_std_wav(src, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", str(SR), "-sample_fmt", "s16",
                    "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                           "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                           "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,treble=g=2", dst], check=True)


def tts_line(text, out_wav, **over):
    """Voice one line to out_wav (mono 44.1 kHz). Returns seconds."""
    c = cfg(); c.update(over)
    if os.environ.get("VOICE_DRY_RUN"):
        dur = max(1.2, len(text.split()) * 0.32)
        t = np.arange(int(dur * SR)) / SR
        a = (0.05 * np.sin(2 * np.pi * 220 * t)).astype(np.float32)
        with wave.open(out_wav, "w") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
        return dur
    if c["engine"] == "stock":
        body = json.dumps({"text": text, "target_language_code": LANG, "model": "bulbul:v3", "speaker": c["speaker"],
                           "pace": c["pace"], "temperature": c["temperature"], "speech_sample_rate": 44100}).encode()
        try:
            data = _post(TTS_API, body, "application/json")
        except RuntimeError as e:
            # 1 Jan 2027: bulbul:v3 returns HTTP 500 for speech_sample_rate 44100/48000/32000; 24000 works.
            # Fall back to 24 kHz (ffmpeg below resamples to 44.1 kHz anyway).
            if "HTTP 500" not in str(e):
                raise
            b = json.loads(body); b["speech_sample_rate"] = 24000
            data = _post(TTS_API, json.dumps(b).encode(), "application/json")
        b64 = data["audios"][0]
    else:
        body, ctype = _multipart({"text": text, "language_code": LANG, "voice_id": VOICE_ID, "pace": c["pace"],
                                  "speech_sample_rate": 44100})
        data = _post(CLONE_API, body, ctype)
        b64 = data.get("audio_b64") or data["audio"]
    raw = tempfile.mktemp(suffix=".wav")
    open(raw, "wb").write(base64.b64decode(b64))
    _to_std_wav(raw, out_wav)
    return len(_read_wav(out_wav)) / SR


def voice_lines(lines, workdir):
    os.makedirs(workdir, exist_ok=True)
    out = []
    for i, line in enumerate(lines):
        p = os.path.join(workdir, f"vo_{i:02d}.wav")
        out.append((p, tts_line(line, p)))
    return out


def build_vo_track(clips, starts, total, out_wav):
    track = np.zeros(int(total * SR) + SR, dtype=np.float32)
    for (p, _), st in zip(clips, starts):
        a = _read_wav(p)
        i = int(st * SR)
        track[i:i + len(a)] += a[:max(0, len(track) - i)]
    pk = np.max(np.abs(track)) or 1
    track = track / pk * 0.9
    with wave.open(out_wav, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((track * 32767).astype(np.int16).tobytes())


def mix_into(video, vo_wav, out):
    fc = ("[0:a]volume=0.55[m];[1:a]asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];"
          "[md][v]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", vo_wav, "-filter_complex", fc, "-map", "0:v",
                    "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
