#!/usr/bin/env python3
"""Deterministic media prober for reel-director. Never infers specs from filenames."""
import argparse
import json
import os
import shutil
import subprocess
import sys

MEDIA_EXTS = {".mov", ".mp4", ".m4v", ".mkv", ".webm", ".avi", ".jpg", ".jpeg", ".png", ".heic", ".mp3", ".m4a", ".wav"}


def find_bin(name, bin_dir=None):
    if bin_dir:
        cand = os.path.join(bin_dir, name)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    found = shutil.which(name)
    if found:
        return found
    return None


def probe_one(ffprobe, path):
    cmd = [
        ffprobe, "-v", "error",
        "-show_entries",
        "format=filename,format_name,duration,size,bit_rate:"
        "stream=index,codec_type,codec_name,profile,level,width,height,r_frame_rate,avg_frame_rate,"
        "pix_fmt,color_space,color_transfer,color_primaries,color_range,sample_rate,channels,nb_frames",
        "-of", "json", path,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return {"path": path, "ok": False, "error": r.stderr.strip() or f"ffprobe exit {r.returncode}"}
    data = json.loads(r.stdout)
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    vstreams = [s for s in streams if s.get("codec_type") == "video"]
    astreams = [s for s in streams if s.get("codec_type") == "audio"]
    v0 = vstreams[0] if vstreams else {}
    ct = (v0.get("color_transfer") or "").lower()
    cp = (v0.get("color_primaries") or "").lower()
    is_hdr = any(k in ct or k in cp for k in ("arib-std-b67", "smpte2084", "bt2020"))
    return {
        "path": path,
        "file": os.path.basename(path),
        "ok": True,
        "duration_s": round(float(fmt.get("duration", 0.0)), 3) if fmt.get("duration") else 0.0,
        "size_bytes": int(fmt.get("size", 0)) if fmt.get("size") else 0,
        "bit_rate": int(fmt.get("bit_rate", 0)) if fmt.get("bit_rate") else 0,
        "video": {
            "codec": v0.get("codec_name"),
            "profile": v0.get("profile"),
            "width": v0.get("width"),
            "height": v0.get("height"),
            "r_frame_rate": v0.get("r_frame_rate"),
            "avg_frame_rate": v0.get("avg_frame_rate"),
            "pix_fmt": v0.get("pix_fmt"),
            "color_space": v0.get("color_space"),
            "color_transfer": v0.get("color_transfer"),
            "color_primaries": v0.get("color_primaries"),
            "is_hdr": is_hdr,
        } if v0 else None,
        "audio_tracks": [
            {
                "index": a.get("index"),
                "codec": a.get("codec_name"),
                "sample_rate": a.get("sample_rate"),
                "channels": a.get("channels"),
            }
            for a in astreams
        ],
    }


def main():
    ap = argparse.ArgumentParser(description="Probe local media file(s) and return deterministic metadata.")
    ap.add_argument("target", help="Media file or directory to probe")
    ap.add_argument("--ffmpeg-bin", default=None, help="Directory containing ffmpeg/ffprobe binaries")
    ap.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    ap.add_argument("--dry-run", action="store_true", help="Show files that would be probed without running ffprobe")
    args = ap.parse_args()

    if not os.path.exists(args.target):
        err = {"ok": False, "error": f"Path not found: {args.target}"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(2)

    if os.path.isdir(args.target):
        files = sorted(
            os.path.join(args.target, f)
            for f in os.listdir(args.target)
            if not f.startswith(".") and os.path.splitext(f)[1].lower() in MEDIA_EXTS
        )
    else:
        files = [args.target]

    if args.dry_run:
        out = {"ok": True, "dry_run": True, "count": len(files), "files": files}
        print(json.dumps(out, indent=2) if args.json else f"Would probe {len(files)} file(s).")
        return

    ffprobe = find_bin("ffprobe", args.ffmpeg_bin)
    if not ffprobe:
        err = {"ok": False, "error": "ffprobe not found on PATH or --ffmpeg-bin"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(1)

    results = [probe_one(ffprobe, p) for p in files]
    payload = {"ok": all(r["ok"] for r in results), "count": len(results), "assets": results}
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        for r in results:
            if not r["ok"]:
                print(f"FAIL {r['path']}: {r['error']}")
                continue
            v = r["video"] or {}
            hdr = "HDR" if v.get("is_hdr") else "SDR"
            print(
                f"{r['file']:28s} | {r['duration_s']:6.2f}s | {v.get('width',0)}x{v.get('height',0)} | "
                f"{v.get('r_frame_rate','-')} | {hdr:3s} | audio={len(r['audio_tracks'])}"
            )
    sys.exit(0 if payload["ok"] else 1)


if __name__ == "__main__":
    main()
