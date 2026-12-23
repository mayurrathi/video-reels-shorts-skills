#!/usr/bin/env python3
"""EBU 4-layer deterministic media verification gate for reel-director."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys


def find_bin(name, bin_dir=None):
    if bin_dir:
        cand = os.path.join(bin_dir, name)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return shutil.which(name)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def parse_fps(frac):
    if not frac or "/" not in frac:
        return 0.0
    n, d = frac.split("/", 1)
    return float(n) / float(d) if float(d) else 0.0


def main():
    ap = argparse.ArgumentParser(description="Verify rendered video against EBU + Reels/Shorts delivery specs.")
    ap.add_argument("video", help="Rendered MP4 to verify")
    ap.add_argument("--expect-width", type=int, default=1080)
    ap.add_argument("--expect-height", type=int, default=1920)
    ap.add_argument("--expect-fps", type=float, default=30.0)
    ap.add_argument("--target-lufs", type=float, default=-14.0)
    ap.add_argument("--lufs-tol", type=float, default=1.5)
    ap.add_argument("--max-true-peak", type=float, default=-1.0)
    ap.add_argument("--ffmpeg-bin", default=None)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not os.path.isfile(args.video):
        err = {"ok": False, "error": f"File not found: {args.video}"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(2)

    if args.dry_run:
        out = {"ok": True, "dry_run": True, "video": args.video, "expect": f"{args.expect_width}x{args.expect_height}@{args.expect_fps}"}
        print(json.dumps(out, indent=2) if args.json else f"Dry run OK for {args.video}")
        return

    ffmpeg = find_bin("ffmpeg", args.ffmpeg_bin)
    ffprobe = find_bin("ffprobe", args.ffmpeg_bin)
    if not ffmpeg or not ffprobe:
        err = {"ok": False, "error": "ffmpeg/ffprobe not found on PATH or --ffmpeg-bin"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(1)

    p = run([
        ffprobe, "-v", "error",
        "-show_entries", "format=duration,size,bit_rate:stream=codec_type,codec_name,profile,width,height,r_frame_rate,avg_frame_rate,pix_fmt,color_space,color_transfer,color_primaries,sample_rate,channels,nb_frames",
        "-of", "json", args.video,
    ])
    if p.returncode != 0:
        err = {"ok": False, "error": f"ffprobe failed: {p.stderr.strip()}"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(1)

    meta = json.loads(p.stdout)
    fmt = meta.get("format", {})
    streams = meta.get("streams", [])
    v0 = next((s for s in streams if s.get("codec_type") == "video"), None)
    a0 = next((s for s in streams if s.get("codec_type") == "audio"), None)

    checks = []
    def add_check(name, passed, detail):
        checks.append({"check": name, "passed": bool(passed), "detail": detail})

    if not v0:
        add_check("video_stream", False, "missing video stream")
    else:
        w, h = int(v0.get("width", 0)), int(v0.get("height", 0))
        rfps = parse_fps(v0.get("r_frame_rate"))
        afps = parse_fps(v0.get("avg_frame_rate"))
        add_check("resolution", w == args.expect_width and h == args.expect_height, f"{w}x{h} (expect {args.expect_width}x{args.expect_height})")
        add_check("cfr_fps", abs(rfps - args.expect_fps) < 0.05 and abs(afps - args.expect_fps) < 0.05, f"r={rfps:.2f}, avg={afps:.2f}")
        add_check("codec_pixfmt", v0.get("codec_name") == "h264" and v0.get("pix_fmt") == "yuv420p", f"{v0.get('codec_name')}/{v0.get('pix_fmt')}")

    add_check("audio_stream", a0 is not None and a0.get("codec_name") == "aac", f"{a0.get('codec_name') if a0 else 'missing'}")

    # Baseband picture detectors
    bd = run([ffmpeg, "-hide_banner", "-i", args.video, "-vf", "blackdetect=d=0.25:pix_th=0.10", "-an", "-f", "null", "-"])
    blacks = [ln.strip() for ln in bd.stderr.splitlines() if "blackdetect" in ln]
    add_check("blackdetect", len(blacks) == 0, f"{len(blacks)} black intervals >=0.25s")

    fd = run([ffmpeg, "-hide_banner", "-i", args.video, "-vf", "freezedetect=n=-60dB:d=1.5", "-an", "-f", "null", "-"])
    freezes = [ln.strip() for ln in fd.stderr.splitlines() if "freeze_start" in ln]
    add_check("freezedetect", len(freezes) == 0, f"{len(freezes)} freeze intervals >=1.5s")

    # Baseband audio detectors
    sd = run([ffmpeg, "-hide_banner", "-i", args.video, "-af", "silencedetect=noise=-40dB:d=1.5", "-vn", "-f", "null", "-"])
    sils = [ln.strip() for ln in sd.stderr.splitlines() if "silence_start" in ln]
    add_check("silencedetect", len(sils) == 0, f"{len(sils)} silence intervals >=1.5s")

    eb = run([ffmpeg, "-hide_banner", "-i", args.video, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
    m_i = re.findall(r"I:\s+(-?\d+\.\d+)\s+LUFS", eb.stderr)
    m_tp = re.findall(r"Peak:\s+(-?\d+\.\d+)\s+dBFS", eb.stderr)
    lufs = float(m_i[-1]) if m_i else None
    tp = float(m_tp[-1]) if m_tp else None
    add_check("loudness_lufs", lufs is not None and abs(lufs - args.target_lufs) <= args.lufs_tol, f"{lufs} LUFS (target {args.target_lufs}±{args.lufs_tol})")
    add_check("true_peak", tp is not None and tp <= args.max_true_peak, f"{tp} dBFS (limit <= {args.max_true_peak})")

    passed_all = all(c["passed"] for c in checks)
    report = {
        "ok": passed_all,
        "file": args.video,
        "duration_s": round(float(fmt.get("duration", 0.0)), 3),
        "size_mb": round(int(fmt.get("size", 0)) / (1024 * 1024), 2),
        "bit_rate_mbps": round(int(fmt.get("bit_rate", 0)) / 1_000_000, 2),
        "lufs": lufs,
        "true_peak_dbfs": tp,
        "checks": checks,
    }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASS" if passed_all else "FAIL"
        print(f"[{status}] {os.path.basename(args.video)} | {report['duration_s']}s | {report['size_mb']} MB | {lufs} LUFS | TP {tp} dBFS")
        for c in checks:
            mark = "OK" if c["passed"] else "FAIL"
            print(f"  - {mark:4s} {c['check']:15s}: {c['detail']}")
    sys.exit(0 if passed_all else 1)


if __name__ == "__main__":
    main()
