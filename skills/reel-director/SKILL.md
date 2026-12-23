---
name: reel-director
description: >-
  Edits, reframes, scores, voices, captions, and verifies vertical 9:16 Instagram
  Reels, YouTube Shorts, and TikTok videos from local mp4/mov assets using typed
  FFmpeg scripts, HyperFrames GSAP graphics, and EBU two-tier QA. Trigger on
  reels, shorts, mov/mp4, 9:16, HDR-to-SDR, Hindi/Punjabi VO, captions, or LUFS.
  Don't use for generative AI video synthesis, 3D VFX, or audio-only podcasts.
license: MIT
compatibility: >-
  Requires FFmpeg 6+ (with zscale, libx264, loudnorm, and -fps_mode), ffprobe,
  Python 3.9+, and Node 22+ for HyperFrames (hyperframes@0.8.34). Supports
  continuous VO import (Gemini 2.5 TTS, ElevenLabs, human recordings) and
  optional edge-tts/gtts for scratch timing.
metadata:
  version: "2.0.0"
  author: "mayurrathi"
  category: "video-editing"
  tags: "video, reels, shorts, ffmpeg, hyperframes, voiceover, captions, verification"
---

# Reel Director (v2.0.0)

Unified, verification-driven vertical video production skill combining story craft, rhythmic pacing, typed local FFmpeg pipelines, HyperFrames HTML/GSAP motion graphics, platform-specific Reels/Shorts optimization, and EBU 4-layer two-tier QA.

## Iron Guardrails (Non-Negotiable)

1. **Probe before planning.** Never infer resolution, fps, HDR transfer, or audio streams from filenames. Always run `scripts/probe.py <path> --json` first and inspect visual/audio content before writing an EDL.
2. **Never touch originals.** Source `.MOV`/`.mp4`/`.jpg` files are strictly read-only. Create an isolated build folder (`reel_build/`) and write final deliverables next to the source folder.
3. **Never use removed `-vsync` flags.** FFmpeg 9 hard-removed `-vsync`. Always use `-fps_mode cfr` (or `vfr`).
4. **Zero exit code never certifies a valid deliverable.** Always pass the **Two-Tier Verification Gate** (`scripts/verify_media.py` objective EBU QC + `scripts/contact_sheet.py` VLM pixel review).
5. **Audit raw audio before keeping ambience.** Listen to or inspect every kept clip's audio. Mute clips containing unwanted background chatter, slang, or wind noise. Never fabricate transcript text or unverified URLs.
6. **Protect faces, safe zones, and script legibility.** Never cover a speaker's face. Keep all UI inside platform safe margins (`--safe` snapshot pass required before clean render). Never use em dashes (`—`). When VoiceOver is in **Hindi or Punjabi**, use native **Devanagari** (`Noto Sans Devanagari`) or **Gurmukhi** (`Noto Sans Gurmukhi`) fonts inside a high-contrast dark frosted backdrop card (`rgba(14,10,7,0.78)`).
7. **Continuous VoiceOver performance.** Never ship robotic per-line `gTTS` or macOS `say` on emotional/storytelling reels. Prefer a single continuous vocal take (human recording, Gemini 2.5 Native TTS via Google AI Studio, ElevenLabs Multilingual, or Sarvam Bulbul) and align visual cuts + captions to its natural phrase boundaries.
8. **Platform copyright & execution safety.** On **YouTube Shorts >60s**, ANY Content ID match causes a global block — use only commercial-cleared music/SFX and warn before using meme audio. Never run `hyperframes render` under `nohup ... &`.

## Platform & Paradigm Routing

- **Instagram Reels:** Optimize for **Sends Per Reach (DM shares)** + watch time/replays + low 1–3s skip rate; `15–45 s` sweet spot; Trial Reels for hook testing; strict 5-hashtag cap; hold tail frame `0.4 s` (`tpad=stop_mode=clone`).
- **YouTube Shorts:** Optimize for **Viewed vs. Swiped Away** + Average % Viewed (`65%+` under 30s, `50%+` 30–60s); seamless loop back into frame 0; for 60s–3 min Shorts insert a visual/curiosity reset every 15–20s; strict `-14 LUFS`, `<= -1.0 dBTP`, zero uncleared audio over 60s.
- **Execution Engine:** Default to **Typed Local FFmpeg + HyperFrames** (real camera footage + HTML/GSAP graphics). Route to Remotion (React design systems), OpenTimelineIO `.otio` / FCPXML (Resolve/FCP/Premiere human handoff), DaVinci Resolve Studio 21.1+ MCP (local finishing), or Shotstack MCP (cloud batch) per [references/master-video-editing-compendium.md](references/master-video-editing-compendium.md).

## Fixed 10-Stage Deterministic Pipeline

1. **Probe (`scripts/probe.py`)**: Measure codec, resolution, fps, `pix_fmt`, HDR transfer (`arib-std-b67`, `smpte2084`, `bt2020`), duration, and audio tracks.
2. **Triage & Story Plan**: Build contact sheets (`scripts/contact_sheet.py`) and audit audio. Design Hook-Story-CTA, 3-second visual variety, and platform-specific retention hook -> write frame-exact `edl.json`.
3. **Continuous VoiceOver**: Import continuous human/Gemini/ElevenLabs VO (or use `scripts/tts_vo.py` for scratch timing only), audit pronunciation, and extract natural phrase timestamps.
4. **HDR-to-SDR + Frame-Exact Reframe**: Tonemap 10-bit HLG/PQ HDR -> 8-bit SDR `BT.709` (`zscale` + `tonemap=hable`), apply animated `cx0->cx1` 9:16 crop, snap every segment to integer 30 fps frames (`setpts=N/30/TB`), and add `tpad=stop_mode=clone` tail hold.
5. **Framing Verification**: Inspect assembled `aroll.mp4` via `scripts/contact_sheet.py`; run `--grid` (10% vertical yellow lines) on any off-center source clip before building overlays.
6. **Audio Mix & Loudness**: Mix `-16 LUFS` voice + subtle ambience (`-14` to `-22 dB`) + ducked royalty-free music (`-10` to `-12 dB` smooth ramps under speech) + restrained SFX (`<= 1` hit per 5–8s). Run two-pass `loudnorm` to `-14.0 LUFS`, `TP <= -1.5 dBTP`.
7. **HyperFrames Motion & Captions**: Generate `index.html` (`1080x1920`, `30fps`) with **inlined `@font-face` CSS** (StaticGuard requirement), flex-centered wrappers (no CSS `transform` conflict with GSAP `y`), `immediateRender: false`, `frame / 30 - 0.002` cut timing, and `--safe` red overlay toggle.
8. **Lint & Safe-Zone Snapshot Gate**: Run `npx --yes hyperframes@0.8.34 lint` (`0 errors` required) + `--safe` snapshots across all beats; visually verify contrast, safe margins, and face clearance.
9. **Clean Render & Delivery Encode**: Rebuild without `--safe` (assert `0` red-guide matches), run `npx --yes hyperframes@0.8.34 render --quality high`, encode `*_1080p.mp4` (`H.264 High@4.2`, `CRF 16`, `maxrate 20M`, `yuv420p`, `BT.709`, `+faststart`, `AAC 256k 48kHz`, `alimiter=-1.5dB`) + `*_phone_720p.mp4` (`720x1280`, `CRF 26`).
10. **Two-Tier Mandatory Verification Gate**:
    - **Tier 1 (Objective):** `scripts/verify_media.py <master.mp4> --json` (must pass `9/9` EBU wrapper/bitstream/baseband checks).
    - **Tier 2 (VLM Vision):** `scripts/contact_sheet.py <master.mp4> --tiles 3x2` (or `4x4` + `--cuts segments.json`) and inspect actual rendered pixels.

## Bundled Typed Scripts

Every script supports `--help`, `--dry-run`, `--json`, and `--ffmpeg-bin <dir>`:
- `scripts/probe.py <path> [--json]` — Deterministic stream & HDR prober.
- `scripts/contact_sheet.py <video> --out <jpg> [--tiles 3x2|4x4] [--grid] [--cuts segments.json]` — Token-efficient VLM sheets & 10%-grid crop probes.
- `scripts/verify_media.py <video> [--expect-width 1080] [--expect-height 1920] [--expect-fps 30] [--json]` — EBU 4-layer QC gate.
- `scripts/tts_vo.py --script <json> --out-dir <dir> [--engine auto|edge-tts|gtts|macos-say] [--json]` — Draft/scratch VO timing synthesizer.

## Progressive Disclosure References (One Level Deep)

| Reference File | Load When |
|---|---|
| [references/storytelling-and-pacing.md](references/storytelling-and-pacing.md) | Designing hooks, POV/nostalgia/talking-head arcs, shot-length medians, and Bold / Warm Nostalgia / Dark Studio looks. |
| [references/platform-specs-and-safezones.md](references/platform-specs-and-safezones.md) | Checking 2026 Instagram Reels vs. YouTube Shorts algorithm signals, safe zones, bitrates, Content ID rules, and EBU QC thresholds. |
| [references/hyperframes-and-ffmpeg-gotchas.md](references/hyperframes-and-ffmpeg-gotchas.md) | Solving 10-bit HLG HDR tonemapping, `cx` grid panning, HyperFrames StaticGuard/GSAP traps, Devanagari/Gurmukhi backdrops, and continuous VO alignment. |
| [references/master-video-editing-compendium.md](references/master-video-editing-compendium.md) | Needing the full cross-skill index (13 local skills, 56 effects, 20 Ghost Editor recipes), all 5 agentic paradigms (Remotion, OTIO, Resolve MCP, Shotstack), AAIF cross-platform rules, and `llms.txt` documentation URLs. |

## Structured Output Contract

End every completed video task with:
- **Status:** `Done:` or `Failed:` with measured duration, resolution, fps, codec, bitrate, LUFS, and true peak.
- **Deliverables:** Clickable `file://` links to master 1080p MP4, 720p phone copy, and QA contact sheets.
- **Steps / Check / Look / Notes:** Stages run (noting any muted clips), `verify_media.py` results, inspected contact-sheet paths (or explicit `"pixels not inspected"`), and follow-up options.
