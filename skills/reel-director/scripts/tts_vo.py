#!/usr/bin/env python3
"""Synthesize expressive continuous multilingual voiceover (Hindi/Punjabi/English).
Supports free-tier conversational APIs (gemini-tts, sarvam, elevenlabs) + free HF svara-hf / local indic-parler."""
import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
import wave


def find_bin(name, bin_dir=None):
    if bin_dir:
        cand = os.path.join(bin_dir, name)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return shutil.which(name)


def probe_dur(ffprobe, path):
    r = subprocess.run([
        ffprobe, "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", path,
    ], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "ffprobe failed")
    return float(r.stdout.strip().split(",")[0])


def load_env_key(names, env_file=None):
    for n in names:
        if os.environ.get(n):
            return os.environ[n].strip()
    cands = [env_file] if env_file else [os.path.join(os.getcwd(), ".env")]
    for p in cands:
        if p and os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    k, v = line.split("=", 1)
                    if k.strip() in names and v.strip():
                        return v.strip().strip('"').strip("'")
    return None


def synth_gemini_tts(api_key, text, voice, style_prompt, out_wav, model="gemini-2.5-flash-preview-tts"):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    prompt = f"{style_prompt}\n\nSpeak ONLY the following text verbatim:\n{text}" if style_prompt else text
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
        },
    }
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    parts = res["candidates"][0]["content"]["parts"]
    inline = next((p["inlineData"] for p in parts if "inlineData" in p), None)
    if not inline or not inline.get("data"):
        raise RuntimeError(f"Gemini TTS returned no inline audio: {json.dumps(res)[:300]}")
    pcm = base64.b64decode(inline["data"])
    m_rate = re.search(r"rate=(\d+)", inline.get("mimeType", "audio/L16;rate=24000"))
    sr = int(m_rate.group(1)) if m_rate else 24000
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm)


def synth_sarvam(api_key, text, speaker, lang_code, out_wav, model="bulbul:v2"):
    url = "https://api.sarvam.ai/text-to-speech"
    payload = {
        "inputs": [text],
        "target_language_code": lang_code,
        "speaker": speaker,
        "model": model,
        "enable_preprocessing": True,
    }
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "api-subscription-key": api_key}, method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    audio_b64 = res["audios"][0]
    with open(out_wav, "wb") as f:
        f.write(base64.b64decode(audio_b64))


def synth_elevenlabs(api_key, text, voice_id, out_mp3, model="eleven_multilingual_v2"):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    payload = {
        "text": text,
        "model_id": model,
        "voice_settings": {"stability": 0.45, "similarity_boost": 0.78, "style": 0.35, "use_speaker_boost": True},
    }
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "xi-api-key": api_key, "Accept": "audio/mpeg"}, method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        with open(out_mp3, "wb") as f:
            f.write(resp.read())


def main():
    ap = argparse.ArgumentParser(description="Generate VO audio clips + measured timing manifest from a JSON script.")
    ap.add_argument("--script", required=True, help="JSON list of {id, text, pause_after?}")
    ap.add_argument("--out-dir", required=True, help="Output directory for WAV clips and vo_manifest.json")
    ap.add_argument(
        "--engine", default="auto",
        choices=["auto", "gemini-tts", "sarvam", "elevenlabs", "svara-hf", "indic-parler", "edge-tts", "gtts", "macos-say"],
        help="TTS engine (auto prefers gemini-tts/sarvam/elevenlabs if API key present, else svara-hf)",
    )
    ap.add_argument("--env-file", default=None, help="Optional .env file containing API keys")
    ap.add_argument("--gemini-voice", default="Enceladus", help="Gemini Native TTS voice (Enceladus, Charon, Orus, Puck)")
    ap.add_argument(
        "--style-prompt",
        default="Speak warmly and naturally in conversational storytelling tone with real human breathing and gentle pauses, never like a formal news anchor.",
        help="Conversational style direction for gemini-tts",
    )
    ap.add_argument("--sarvam-speaker", default="abhilash", help="Sarvam Bulbul speaker name")
    ap.add_argument("--sarvam-lang", default="hi-IN", help="Sarvam target_language_code (e.g. hi-IN, pa-IN)")
    ap.add_argument("--eleven-voice", default="pNInz6obpgDQGcFmaJgB", help="ElevenLabs voice_id")
    ap.add_argument("--voice", default="hi-IN-MadhurNeural", help="edge-tts neural voice name")
    ap.add_argument("--lang", default="hi", help="Language code for gTTS fallback (e.g. hi, pa, en)")
    ap.add_argument("--language", default="Hindi (हिन्दी)", help="Language label for svara-hf")
    ap.add_argument("--gender", default="Male", choices=["Male", "Female"], help="Speaker gender for svara-hf")
    ap.add_argument("--speaker-desc", default="Rohit speaks slowly and warmly in a deep, nostalgic, expressive tone.", help="Style description for indic-parler")
    ap.add_argument("--rate", default="-6%")
    ap.add_argument("--pitch", default="-2Hz")
    ap.add_argument("--python", default=sys.executable)
    ap.add_argument("--ffmpeg-bin", default=None)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not os.path.isfile(args.script):
        err = {"ok": False, "error": f"Script JSON not found: {args.script}"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(2)

    with open(args.script, encoding="utf-8") as f:
        lines = json.load(f)

    gemini_key = load_env_key(["GEMINI_API_KEY", "GOOGLE_API_KEY"], args.env_file)
    sarvam_key = load_env_key(["SARVAM_API_KEY"], args.env_file)
    eleven_key = load_env_key(["ELEVENLABS_API_KEY"], args.env_file)

    def has_mod(mod):
        return subprocess.run([args.python, "-c", f"import {mod}"], capture_output=True, text=True).returncode == 0

    if args.engine != "auto":
        engine = args.engine
    elif gemini_key:
        engine = "gemini-tts"
    elif sarvam_key:
        engine = "sarvam"
    elif eleven_key:
        engine = "elevenlabs"
    elif has_mod("gradio_client"):
        engine = "svara-hf"
    elif has_mod("parler_tts"):
        engine = "indic-parler"
    elif has_mod("edge_tts"):
        engine = "edge-tts"
    elif has_mod("gtts"):
        engine = "gtts"
    else:
        engine = "macos-say"

    if args.dry_run:
        out = {
            "ok": True,
            "dry_run": True,
            "engine": engine,
            "voice": args.gemini_voice if engine == "gemini-tts" else (args.sarvam_speaker if engine == "sarvam" else (args.eleven_voice if engine == "elevenlabs" else args.language)),
            "key_detected": bool(gemini_key if engine == "gemini-tts" else (sarvam_key if engine == "sarvam" else (eleven_key if engine == "elevenlabs" else True))),
            "lines": len(lines),
            "out_dir": args.out_dir,
        }
        print(json.dumps(out, indent=2) if args.json else f"Would synthesize {len(lines)} lines with {engine}")
        return

    ffmpeg = find_bin("ffmpeg", args.ffmpeg_bin)
    ffprobe = find_bin("ffprobe", args.ffmpeg_bin)
    if not ffmpeg or not ffprobe:
        err = {"ok": False, "error": "ffmpeg/ffprobe not found on PATH or --ffmpeg-bin"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(1)

    os.makedirs(args.out_dir, exist_ok=True)
    manifest = []

    for idx, item in enumerate(lines):
        lid = item["id"]
        text = item["text"].strip()
        ext = ".mp3" if engine in ("elevenlabs", "edge-tts", "gtts") else (".aiff" if engine == "macos-say" else ".wav")
        raw_path = os.path.join(args.out_dir, f"{idx:02d}_{lid}_raw{ext}")
        wav_path = os.path.join(args.out_dir, f"{idx:02d}_{lid}.wav")

        try:
            if engine == "gemini-tts":
                if not gemini_key:
                    raise RuntimeError("GEMINI_API_KEY not set (get free key at https://aistudio.google.com/apikey)")
                synth_gemini_tts(gemini_key, text, args.gemini_voice, args.style_prompt, raw_path)
            elif engine == "sarvam":
                if not sarvam_key:
                    raise RuntimeError("SARVAM_API_KEY not set (get free credits at https://dashboard.sarvam.ai)")
                synth_sarvam(sarvam_key, text, args.sarvam_speaker, args.sarvam_lang, raw_path)
            elif engine == "elevenlabs":
                if not eleven_key:
                    raise RuntimeError("ELEVENLABS_API_KEY not set (10k free chars/mo at https://elevenlabs.io)")
                synth_elevenlabs(eleven_key, text, args.eleven_voice, raw_path)
            elif engine == "svara-hf":
                code = (
                    "import shutil, sys; from gradio_client import Client\n"
                    "c = Client('kenpath/svara-tts')\n"
                    "r = c.predict(language=sys.argv[1], gender=sys.argv[2], text=sys.argv[3], "
                    "temperature=0.65, top_p=0.80, repetition_penalty=1.10, max_new_tokens=2048, api_name='/generate_speech')\n"
                    "p = r[0] if isinstance(r, (list, tuple)) else r\n"
                    "p = p.get('path') or p.get('url') if isinstance(p, dict) else p\n"
                    "shutil.copy2(p, sys.argv[4])\n"
                )
                r = subprocess.run([args.python, "-c", code, args.language, args.gender, text, raw_path], capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr.strip())
            elif engine == "indic-parler":
                code = (
                    "import sys, torch, soundfile as sf\n"
                    "if not hasattr(torch.jit, 'script'):\n"
                    "    torch.jit.script = lambda fn=None, *a, **kw: fn if fn is not None else (lambda f: f)\n"
                    "from parler_tts import ParlerTTSForConditionalGeneration\n"
                    "from transformers import AutoTokenizer\n"
                    "dev = 'mps' if torch.backends.mps.is_available() else 'cpu'\n"
                    "mid = 'ai4bharat/indic-parler-tts'\n"
                    "m = ParlerTTSForConditionalGeneration.from_pretrained(mid).to(dev, torch.float32).eval()\n"
                    "tok = AutoTokenizer.from_pretrained(mid)\n"
                    "dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)\n"
                    "di = dtok(sys.argv[2], return_tensors='pt').to(dev)\n"
                    "pi = tok(sys.argv[1], return_tensors='pt').to(dev)\n"
                    "with torch.no_grad(): g = m.generate(input_ids=di.input_ids, attention_mask=di.attention_mask, prompt_input_ids=pi.input_ids, prompt_attention_mask=pi.attention_mask, do_sample=True)\n"
                    "sf.write(sys.argv[3], g.cpu().float().numpy().squeeze(), m.config.sampling_rate)\n"
                )
                r = subprocess.run([args.python, "-c", code, text, args.speaker_desc, raw_path], capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr.strip())
            elif engine == "edge-tts":
                code = (
                    "import asyncio, sys, edge_tts\n"
                    "async def run():\n"
                    "    await asyncio.wait_for(edge_tts.Communicate(sys.argv[1], voice=sys.argv[2], rate=sys.argv[3], pitch=sys.argv[4]).save(sys.argv[5]), timeout=15)\n"
                    "asyncio.run(run())\n"
                )
                r = subprocess.run([args.python, "-c", code, text, args.voice, args.rate, args.pitch, raw_path], capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr.strip())
            elif engine == "gtts":
                code = "import sys; from gtts import gTTS; gTTS(text=sys.argv[1], lang=sys.argv[2], tld='co.in').save(sys.argv[3])"
                r = subprocess.run([args.python, "-c", code, text, args.lang, raw_path], capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr.strip())
            else:
                r = subprocess.run(["say", "-v", "Lekha", "-r", "155", "-o", raw_path, text], capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr.strip())
        except Exception as e:
            err = {"ok": False, "engine": engine, "error": f"{engine} failed on {lid}: {e}"}
            print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
            sys.exit(1)

        af = (
            "silenceremove=start_periods=1:start_threshold=-45dB:detection=peak,"
            "areverse,silenceremove=start_periods=1:start_threshold=-45dB:detection=peak,areverse,"
            "highpass=f=75,equalizer=f=180:t=q:w=1.2:g=1.8,"
            "acompressor=threshold=-18dB:ratio=2.2:attack=15:release=180,"
            "loudnorm=I=-16:TP=-1.5:LRA=7"
        )
        r2 = subprocess.run([
            ffmpeg, "-y", "-v", "error", "-i", raw_path, "-af", af,
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", wav_path,
        ], capture_output=True, text=True)
        if r2.returncode != 0:
            err = {"ok": False, "error": f"ffmpeg clean failed on {lid}: {r2.stderr.strip()}"}
            print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
            sys.exit(1)

        dur = round(probe_dur(ffprobe, wav_path), 3)
        manifest.append({
            "id": lid,
            "text": text,
            "wav": wav_path,
            "duration_s": dur,
            "pause_after_s": float(item.get("pause_after", 0.45)),
        })

    man_path = os.path.join(args.out_dir, "vo_manifest.json")
    payload = {"ok": True, "engine": engine, "lines": manifest}
    with open(man_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(json.dumps(payload, indent=2, ensure_ascii=False) if args.json else f"Synthesized {len(manifest)} VO acts ({engine}) -> {man_path}")


if __name__ == "__main__":
    main()
