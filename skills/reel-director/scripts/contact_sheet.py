#!/usr/bin/env python3
"""Render token-efficient 3x2 / 4x4 contact sheets, cut-boundary sheets, or 10%-grid crop probes."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile


def find_bin(name, bin_dir=None):
    if bin_dir:
        cand = os.path.join(bin_dir, name)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return shutil.which(name)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe_video_info(ffprobe, path):
    r = run([
        ffprobe, "-v", "error", "-select_streams", "v:0",
        "-show_entries", "format=duration:stream=width,height,color_transfer,color_primaries",
        "-of", "json", path,
    ])
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "ffprobe failed")
    d = json.loads(r.stdout)
    dur = float(d.get("format", {}).get("duration", 0.0))
    s0 = (d.get("streams") or [{}])[0]
    ct = (s0.get("color_transfer") or "").lower()
    cp = (s0.get("color_primaries") or "").lower()
    is_hdr = any(k in ct or k in cp for k in ("arib-std-b67", "smpte2084", "bt2020"))
    return dur, int(s0.get("width", 0)), int(s0.get("height", 0)), is_hdr


def main():
    ap = argparse.ArgumentParser(description="Build VLM-ready contact sheets or 10%-grid framing probes.")
    ap.add_argument("video", help="Input video path")
    ap.add_argument("--out", required=True, help="Output JPEG/PNG path")
    ap.add_argument("--tiles", default="3x2", help="Grid layout WxH (e.g. 3x2 or 4x4)")
    ap.add_argument("--cuts", default=None, help="Optional segments.json to sample frame right after each cut + tail")
    ap.add_argument("--grid", action="store_true", help="Render single frame with 10%% yellow vertical gridlines")
    ap.add_argument("--at", type=float, default=None, help="Timestamp in seconds (used with --grid)")
    ap.add_argument("--ffmpeg-bin", default=None, help="Directory containing ffmpeg/ffprobe binaries")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    ap.add_argument("--dry-run", action="store_true", help="Validate args without rendering")
    args = ap.parse_args()

    if not os.path.isfile(args.video):
        err = {"ok": False, "error": f"Video not found: {args.video}"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(2)

    ffmpeg = find_bin("ffmpeg", args.ffmpeg_bin)
    ffprobe = find_bin("ffprobe", args.ffmpeg_bin)
    if not ffmpeg or not ffprobe:
        err = {"ok": False, "error": "ffmpeg/ffprobe not found on PATH or --ffmpeg-bin"}
        print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
        sys.exit(1)

    if args.dry_run:
        out = {"ok": True, "dry_run": True, "video": args.video, "out": args.out, "tiles": args.tiles, "grid": args.grid}
        print(json.dumps(out, indent=2) if args.json else f"Dry run OK -> {args.out}")
        return

    dur, w, h, is_hdr = probe_video_info(ffprobe, args.video)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    tonemap = (
        "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
        "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
    ) if is_hdr else "format=yuv420p"

    if args.grid:
        ts = args.at if args.at is not None else max(0.1, dur * 0.5)
        vf = f"scale=1280:-2,{tonemap},drawgrid=w=128:h=ih:t=2:c=yellow@0.65"
        r = run([ffmpeg, "-y", "-v", "error", "-ss", f"{ts:.3f}", "-i", args.video, "-frames:v", "1", "-vf", vf, args.out])
        if r.returncode != 0:
            err = {"ok": False, "error": r.stderr.strip()}
            print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
            sys.exit(1)
        res = {"ok": True, "mode": "grid", "at_s": round(ts, 3), "out": args.out}
        print(json.dumps(res, indent=2) if args.json else f"Grid frame written: {args.out}")
        return

    cols, rows = [int(x) for x in args.tiles.lower().split("x")]
    if args.cuts:
        with open(args.cuts, encoding="utf-8") as f:
            segs = json.load(f)
        times = [min(dur - 0.05, float(s["start"]) + 0.04) for s in segs] + [max(0.0, dur - 0.07)]
        total = len(times)
        cols = min(5, total)
        rows = (total + cols - 1) // cols
    else:
        total = cols * rows
        times = [max(0.05, min(dur - 0.05, dur * (i + 0.5) / total)) for i in range(total)]

    # Portrait vs landscape tile sizing (~1280px wide sheet for low VLM token cost)
    is_portrait = h > w
    tw = 270 if is_portrait else 426
    th = 480 if is_portrait else 240

    with tempfile.TemporaryDirectory() as tmp:
        for i, ts in enumerate(times):
            out_f = os.path.join(tmp, f"f_{i:03d}.jpg")
            r = run([
                ffmpeg, "-y", "-v", "error", "-ss", f"{ts:.3f}", "-i", args.video,
                "-frames:v", "1", "-vf", f"scale={tw}:{th},{tonemap}", out_f,
            ])
            if r.returncode != 0:
                err = {"ok": False, "error": f"Frame extract failed at {ts}s: {r.stderr.strip()}"}
                print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
                sys.exit(1)
        r = run([
            ffmpeg, "-y", "-v", "error", "-framerate", "1",
            "-i", os.path.join(tmp, "f_%03d.jpg"),
            "-vf", f"tile={cols}x{rows}:padding=6:color=0x111111",
            "-frames:v", "1", "-q:v", "3", args.out,
        ])
        if r.returncode != 0:
            err = {"ok": False, "error": f"Tile assembly failed: {r.stderr.strip()}"}
            print(json.dumps(err, indent=2) if args.json else err["error"], file=sys.stderr)
            sys.exit(1)

    res = {"ok": True, "mode": "cuts" if args.cuts else "sheet", "tiles": f"{cols}x{rows}", "frames": len(times), "out": args.out}
    print(json.dumps(res, indent=2) if args.json else f"Contact sheet written: {args.out} ({cols}x{rows}, {len(times)} frames)")


if __name__ == "__main__":
    main()
