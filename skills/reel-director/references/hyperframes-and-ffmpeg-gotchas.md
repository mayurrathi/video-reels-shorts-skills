# HyperFrames, FFmpeg, and VoiceOver Engineering Gotchas

## Table of Contents
1. [iPhone 10-Bit HLG HDR to SDR BT.709 Tonemapping](#1-iphone-10-bit-hlg-hdr-to-sdr-bt709-tonemapping)
2. [4K 16:9 to 9:16 Surgical Reframing (`cx` Grid Method)](#2-4k-169-to-916-surgical-reframing-cx-grid-method)
3. [Frame-Exact Sync and Loop Tail Protection](#3-frame-exact-sync-and-loop-tail-protection)
4. [HyperFrames Render Contract and StaticGuard](#4-hyperframes-render-contract-and-staticguard)
5. [Hindi / Punjabi Neural VoiceOver and Audio Ducking](#5-hindi--punjabi-neural-voiceover-and-audio-ducking)

---

## 1. iPhone 10-Bit HLG HDR to SDR BT.709 Tonemapping

Modern iPhone `.MOV` footage is typically `hevc Main 10`, `yuv420p10le`, `bt2020nc`, `arib-std-b67` (HLG HDR) with 2 audio tracks (track 0: stereo AAC, track 1: 4ch spatial audio).
- Always map streams explicitly: `-map 0:v:0 -map 0:a:0`.
- Never drop straight to `yuv420p` without tonemapping (produces washed-out, grey-flat video).
- Use `zscale` + `tonemap=hable` whenever `probe.py` flags `is_hdr: true`:
  ```
  zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.04:saturation=1.10:brightness=0.015
  ```
- Tag output streams explicitly: `-colorspace bt709 -color_primaries bt709 -color_trc bt709`.

---

## 2. 4K 16:9 to 9:16 Surgical Reframing (`cx` Grid Method)

- A `3840x2160` 4K clip cropped to 9:16 uses `1216x2160` (even width) downscaled with `lanczos` to `1080x1920` — zero upscaling and `2,624 px` of horizontal pan headroom.
- Never guess off-center crop coordinates (`cx`). Run `scripts/contact_sheet.py <clip.MOV> --grid --at <sec> --out grid.jpg` to draw 10% yellow vertical gridlines (`cx = 0.1 .. 0.9`), inspect visually, and set `cx0 -> cx1` directly.
- Smooth linear pan expression clamped to valid bounds:
  `x='max(0,min(iw-1216,iw*(cx0+(cx1-cx0)*min(1,t/play_dur))-608))'`

---

## 3. Frame-Exact Sync and Loop Tail Protection

- Snap every segment duration to integer 30 fps frames: `n_frames = round(dur * 30)`, `exact_dur = n_frames / 30`.
- Apply `fps=30,trim=end_frame=<n_frames>,setpts=N/30/TB` on video and `apad,atrim=0:<exact_dur>,asetpts=PTS-STARTPTS` on audio so concatenated segments have zero cumulative A/V drift.
- Add `tpad=stop_mode=clone:stop_duration=0.45` on the final clip so the last frame holds cleanly through the audio fade-out and never flashes black at Instagram's loop boundary.
- If `/opt/homebrew` is unavailable or non-writable, install local native binaries via `npm install ffmpeg-static @ffprobe-installer/ffprobe` inside `work/tools/` and symlink into `work/bin/` (never pollute the HyperFrames `package.json`).

---

## 4. HyperFrames Render Contract and StaticGuard

- **Pin HyperFrames:** Always invoke `npx --yes hyperframes@0.8.34` with Node 22+ on `PATH`.
- **Inline `@font-face` CSS:** HyperFrames StaticGuard validates font families against inline `<style>` rules inside `index.html`, not external `<link>` stylesheets. Read `assets/fonts/fonts.css`, rewrite `url('` to `url('assets/fonts/`, and inject it inline into `<style>`.
- **Unique IDs & Track Indices:** Every `<video>` and `<audio>` element requires a unique `id` and `data-track-index`.
- **No `autoAlpha` on `data-start` elements:** Wrap timed media in a plain `<div>` and animate the wrapper.
- **No `letterSpacing` tweens:** Lint rejects layout-snapping `letterSpacing` animations; animate `scaleX`, `y`, `autoAlpha`, or `filter: blur(...)` instead.
- **Hidden `fromTo` tweens:** Always pass `immediateRender: false` so elements stay hidden until their timeline start time.
- **Cut-aligned `tl.set`:** Nudge cut timestamps by `-0.002 s` (`frame / 30 - 0.002`) so state swaps land cleanly on the first frame of the new shot.
- **No `nohup ... &`:** Run `hyperframes render` as a normal foreground or tracked background command; detached shells cancel the render (`render_cancelled_parent_exited`).

---

## 5. Hindi / Punjabi VoiceOver, Continuous Cadence, and Audio Ducking

- **Why Standard TTS Sounds "AI" vs. Conversational Live Voices (Gemini Live / ChatGPT Voice):** Standard open-source read-aloud TTS (`gTTS`, `svara-tts`) uses formal audiobook cadence with flat comma drops. For genuine human breath, warmth, and conversational emotion, prefer **Free-Tier Native Conversational APIs** (no credit card required) via `scripts/tts_vo.py`:
  1. **Google Gemini Native TTS (`--engine gemini-tts`, `gemini-2.5-flash-preview-tts`):** Free Tier via Google AI Studio (`GEMINI_API_KEY`) — exact Gemini Live voice engine with natural-language directing prompts (`Enceladus` warm intimate male / `Charon` deep grounded male), plus automatic audio-to-JSON word timestamp alignment via `gemini-2.5-flash`.
  2. **Sarvam AI `Bulbul` (`--engine sarvam`, `SARVAM_API_KEY`):** Free signup credits (no card), native Hindi/Punjabi/Hinglish cadence.
  3. **ElevenLabs Free Tier (`--engine elevenlabs`, `ELEVENLABS_API_KEY`):** 10,000 free chars/month (no card), ultra-emotional multilingual narration.
  4. **Zero-Key Fallbacks:** `kenpath/svara-tts` (`--engine svara-hf`, ungated HF Space) or local `BH-Builds/goonj-1-82M` (327 MB).
- **Viral Native Typography (Anti-AI-Box Rule):** For Hindi/Punjabi Reels/Shorts, use native **Devanagari** (`Noto Sans Devanagari 800`) or **Gurmukhi** in **fast 2–3 word rhythmic pop subtitles** with crisp dark outline (`paint-order: stroke fill`) + tight shadow + subtle feathered bottom scrim + inline `#FFE066` keyword pop. **Never** wrap subtitles in bulky rounded bordered cards, top pill badges, or slow `filter: blur()` text fades.
- **Open-Source Music Beds (Local/Free Lyria Alternatives):** Use `scripts/gen_music.py` (`artificialguybr/Stable-Audio-Open-Zero`, `sanchit-gandhi/musicgen-streaming`, `ACE-Music/Ace-Step-v1.5`, or local `facebook/musicgen-small`). Always verify **ZeroGPU quota** and keep a clean royalty-free CC0/local piano-cello track as fallback when anonymous GPU quota is exhausted.
- **Mandatory `read_file` Audio Audition Gate:** Always audition every generated VO Act, music bed, AND the final mixed `master_audio.m4a` via `read_file` BEFORE rendering video — verify pronunciation of local names (e.g., `अमृतसर`, `गियानी`, `मलाईदार`, `पीतल`), speaker timbre consistency, zero accidental vocals in music, and smooth ducking.
- **Align Edit to the Continuous VO:** Never chop up a continuous VO Act into hard-spaced words. Drop each continuous Act WAV into the mix uncut, measure natural phrase timestamps via `silencedetect=n=-35dB:d=0.22` + audition review, snap Devanagari captions to those exact timestamps, and gently duck the music bed (`-10 dB` under speech, swelling in pauses).
- **Native Script & Readable Backdrops for Hindi / Punjabi VO:** When the voiceover is in Hindi or Punjabi, render on-screen captions in native **Devanagari** (`Noto Sans Devanagari` 600/700/800) or **Gurmukhi** (`Noto Sans Gurmukhi`) script — never default to hard-to-read Romanized transliteration over bright/busy footage. Always place a clean dark frosted backdrop card (`rgba(16, 11, 7, 0.78)` with subtle border and padding) behind every Hindi/Punjabi caption block so letterforms stay crisp and legible (`>= 4.5:1` contrast) across every shot.
- Normalize VO to `-16 LUFS` (`highpass=f=80,loudnorm=I=-16:TP=-1.5:LRA=9`), duck the music bed `-10 dB` with `0.35 s` smooth ramps during every VO window, and run final two-pass `loudnorm` to `-14.0 LUFS` with `alimiter=limit=-1.5dB:level=false` so true peak stays safely below `-1.0 dBTP`.
