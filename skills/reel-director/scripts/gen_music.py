#!/usr/bin/env python3
"""Generate bespoke royalty-free instrumental music bed via free open-source Hugging Face models (zero API key)."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time


def find_bin(name, bin_dir=None):
    if bin_dir:
        cand = os.path.join(bin_dir, name)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return shutil.which(name)


def probe_dur(ffprobe, path):
    r = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip().split(",")[0])


def polish_audio(ffmpeg, ffprobe, raw_path, out_path, target_dur):
    cur_dur = probe_dur(ffprobe, raw_path)
    tmp_wav = out_path + ".tmp.wav"
    if target_dur and cur_dur < target_dur - 0.5:
        seg_a = max(1.0, cur_dur - 3.0)
        seg_b_start = min(5.0, cur_dur * 0.15)
        subprocess.run(
            [ffmpeg, "-y", "-v", "error", "-i", raw_path, "-i", raw_path,
             "-filter_complex",
             f"[0:a]atrim=0:{seg_a:.2f},asetpts=PTS-STARTPTS[a];"
             f"[1:a]atrim={seg_b_start:.2f}:{cur_dur:.2f},asetpts=PTS-STARTPTS[b];"
             f"[a][b]acrossfade=d=4.0:c1=tri:c2=tri,atrim=0:{target_dur:.2f}[out]",
             "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", tmp_wav],
            check=True,
        )
        src = tmp_wav
    else:
        src = raw_path

    af = "highpass=f=45,lowpass=f=13000,loudnorm=I=-18:TP=-1.5:LRA=9"
    ext = os.path.splitext(out_path)[1].lower()
    codec = ["-c:a", "pcm_s24le"] if ext == ".wav" else ["-c:a", "aac", "-b:a", "256k"]
    subprocess.run(
        [ffmpeg, "-y", "-v", "error", "-i", src, "-af", af, *codec, "-ar", "48000", "-ac", "2", out_path],
        check=True,
    )
    if os.path.exists(tmp_wav):
        os.remove(tmp_wav)
    return round(probe_dur(ffprobe, out_path), 3)


def main():
    ap = argparse.ArgumentParser(description="Generate open-source instrumental music bed for Reels/Shorts.")
    ap.add_argument("--prompt", required=True, help="Instrumental style/mood/instrument description")
    ap.add_argument("--duration", type=float, default=40.0, help="Target output duration in seconds")
    ap.add_argument("--out", required=True, help="Output .m4a or .wav path")
    ap.add_argument(
        "--engine",
        default="stable-audio-hf",
        choices=["stable-audio-hf", "musicgen-stream-hf", "acestep-hf", "musicgen-local"],
        help="Open-source music generation engine",
    )
    ap.add_argument("--seed", type=int, default=108, help="Deterministic generation seed")
    ap.add_argument("--python", default=sys.executable, help="Python executable with gradio_client or torch/transformers")
    ap.add_argument("--ffmpeg-bin", default=None, help="Directory containing ffmpeg/ffprobe binaries")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.dry_run:
        out = {
            "ok": True,
            "dry_run": True,
            "engine": args.engine,
            "duration_s": args.duration,
            "seed": args.seed,
            "out": args.out,
            "prompt": args.prompt,
        }
        print(json.dumps(out, indent=2) if args.json else f"Would generate {args.duration}s via {args.engine} -> {args.out}")
        return

    ffmpeg = find_bin("ffmpeg", args.ffmpeg_bin)
    ffprobe = find_bin("ffprobe", args.ffmpeg_bin)
    if not ffmpeg or not ffprobe:
        err = {"ok": False, "error": "ffmpeg/ffprobe not found on PATH or --ffmpeg-bin"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    raw_tmp = args.out + ".raw.wav"
    t0 = time.time()

    if args.engine == "stable-audio-hf":
        code = (
            "import shutil, sys; from gradio_client import Client\n"
            "c = Client('artificialguybr/Stable-Audio-Open-Zero')\n"
            "r = c.predict(prompt=sys.argv[1], seconds_total=float(sys.argv[2]), steps=60, cfg_scale=7, api_name='/predict')\n"
            "p = r[0] if isinstance(r, (list, tuple)) else r\n"
            "p = p.get('path') or p.get('url') if isinstance(p, dict) else p\n"
            "shutil.copy2(p, sys.argv[3])\n"
        )
        cmd = [args.python, "-c", code, args.prompt, str(args.duration), raw_tmp]
    elif args.engine == "musicgen-stream-hf":
        code = (
            "import shutil, sys; from gradio_client import Client\n"
            "c = Client('sanchit-gandhi/musicgen-streaming')\n"
            "r = c.predict(text_prompt=sys.argv[1], audio_length_in_s=min(30.0, float(sys.argv[2])), "
            "play_steps_in_s=2.0, seed=float(sys.argv[3]), api_name='/generate_audio')\n"
            "p = r[0] if isinstance(r, (list, tuple)) else r\n"
            "p = p.get('path') or p.get('url') if isinstance(p, dict) else p\n"
            "shutil.copy2(p, sys.argv[4])\n"
        )
        cmd = [args.python, "-c", code, args.prompt, str(args.duration), str(args.seed), raw_tmp]
    elif args.engine == "acestep-hf":
        code = (
            "import shutil, sys; from gradio_client import Client\n"
            "c = Client('ACE-Music/Ace-Step-v1.5')\n"
            "r = c.predict('acestep-v15-xl-turbo', 'simple', sys.argv[1], 'unknown', sys.argv[1], '[inst]', 72, '', '4', "
            "'unknown', 8, 7.0, True, str(sys.argv[3]), None, float(sys.argv[2]), 1, None, '', 0.0, -1, "
            "'Fill the audio semantic mask based on the given conditions:', 1.0, 'text2music', True, 0.0, 1.0, 3.0, "
            "'ode', '', 'mp3', 0.85, True, 2.0, 0, 0.9, 'NO USER INPUT', True, True, True, False, True, False, False, "
            "0.5, 8, 'strings', [], False, api_name='/generation_wrapper')\n"
            "p = r[0] if isinstance(r, (list, tuple)) else r\n"
            "p = p.get('path') or p.get('url') if isinstance(p, dict) else p\n"
            "shutil.copy2(p, sys.argv[4])\n"
        )
        cmd = [args.python, "-c", code, args.prompt, str(args.duration), str(args.seed), raw_tmp]
    else:
        code = (
            "import sys, torch, numpy as np, scipy.io.wavfile as wavfile\n"
            "from transformers import AutoProcessor, MusicgenForConditionalGeneration\n"
            "prompt, out_wav, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])\n"
            "dev = 'mps' if torch.backends.mps.is_available() else 'cpu'\n"
            "proc = AutoProcessor.from_pretrained('facebook/musicgen-small')\n"
            "mdl = MusicgenForConditionalGeneration.from_pretrained('facebook/musicgen-small').to(dev, torch.float32).eval()\n"
            "torch.manual_seed(seed)\n"
            "inp = {k: v.to(dev) for k, v in proc(text=[prompt], padding=True, return_tensors='pt').items()}\n"
            "with torch.no_grad(): out = mdl.generate(**inp, do_sample=True, guidance_scale=3.2, max_new_tokens=1503)\n"
            "sr = mdl.config.audio_encoder.sampling_rate\n"
            "wavfile.write(out_wav, rate=sr, data=out[0,0].cpu().float().numpy().astype(np.float32))\n"
        )
        cmd = [args.python, "-c", code, args.prompt, raw_tmp, str(args.seed)]

    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        err = {"ok": False, "engine": args.engine, "error": r.stderr.strip()[-1200:]}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(1)

    final_dur = polish_audio(ffmpeg, ffprobe, raw_tmp, args.out, args.duration)
    if os.path.exists(raw_tmp):
        os.remove(raw_tmp)

    payload = {
        "ok": True,
        "engine": args.engine,
        "out": args.out,
        "duration_s": final_dur,
        "seed": args.seed,
        "elapsed_s": round(time.time() - t0, 2),
    }
    print(json.dumps(payload, indent=2) if args.json else f"Generated {final_dur:.2f}s via {args.engine} -> {args.out}")


if __name__ == "__main__":
    main()
