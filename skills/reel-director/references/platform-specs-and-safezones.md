# Platform Specs, Safe Zones, 2026 Algorithm Signals & EBU QA Thresholds

## Table of Contents
1. [Instagram Reels vs. YouTube Shorts (2026 Ranking & Content Rules)](#1-instagram-reels-vs-youtube-shorts-2026-ranking--content-rules)
2. [Platform Safe Zones (`1080 x 1920`)](#2-platform-safe-zones-1080-x-1920)
3. [Delivery Encoding Specifications](#3-delivery-encoding-specifications)
4. [EBU 4-Layer Two-Tier QA Pass/Fail Matrix](#4-ebu-4-layer-two-tier-qa-passfail-matrix)

---

## 1. Instagram Reels vs. YouTube Shorts (2026 Ranking & Content Rules)

| Metric / Rule | Instagram Reels | YouTube Shorts |
|---|---|---|
| **Primary Growth Signals** | **Sends Per Reach (DM shares)**, Watch Time / Replays, Saves Per Reach; high 1–3s skip rate caps reach immediately. | **Viewed vs. Swiped Away** ratio + **Average % Viewed (APV)** (`65%+` under 30s, `50%+` 30–60s). |
| **Distribution & Lifespan** | Rolling seed-test → expand loop (24–72h spike); **Trial Reels** lets you test hooks on non-followers before pushing to main grid. | 3-phase pipeline (Cold Seeding 50–500 → Gate → Topic Clustering); evergreen Search & cross-format longevity. |
| **Sweet-Spot Duration** | `15–45 s` (max 3 min; >90s rarely recommended broadly). | `25–58 s` (supports up to 3 min; extended 60s–3 min Shorts require mini-hooks/pattern interrupts every 15–20s). |
| **Looping & Opening** | Visual/text hook by `0.5 s`; `0.4 s` held last frame (`tpad=stop_mode=clone`) prevents loop black flash. | Seamless verbal/visual loop back into frame 0 pushes APV >100%; avoid clickbait hooks that trigger fast swipes. |
| **Copyright & Audio Risk** | Meta Rights Manager; native IG Audio Library safe for personal/creator accounts (restricted on Business). | **CRITICAL:** Shorts **over 60 seconds** with ANY Content ID claim are **globally blocked**. Use only commercial-cleared music/SFX; flag meme audio. |
| **Metadata / Originality** | Strict **5-hashtag cap**; competitor watermarks (TikTok/CapCut outro) are heavily penalized. | Descriptive keyword title for YouTube Search + 2–3 topic tags; native monetization via YPP Shorts ad pool. |

---

## 2. Platform Safe Zones (`1080 x 1920`)

Keep **every** caption, badge, pill, polaroid, and CTA card strictly inside the universal Reels + Shorts safe box:

| Edge | Instagram Reels Clear | YouTube Shorts Clear | Universal Safe Bound (`reel-director`) |
|---|---|---|---|
| Top | `220 px` (`y >= 220`) | `200 px` (`y >= 200`) | **`y >= 220`** |
| Bottom | `450 px` (`y <= 1470`) | `420 px` (`y <= 1500`) | **`y <= 1450`** |
| Left | `35 px` (`x >= 35`) | `40 px` (`x >= 40`) | **`x >= 45`** |
| Right (upper) | `35 px` (`x <= 1045`) | `40 px` (`x <= 1040`) | **`x <= 1035`** (`y < 1155`) |
| Right (lower) | `100 px` (`x <= 980`) | `120 px` (`x <= 960`) | **`x <= 960`** (`y >= 1155`) |

**Hard Rule:** Always build first with `--safe` (`rgba(255,0,0,.28)` guide overlay), snapshot all beats, inspect visually, then rebuild without `--safe` and assert `0` occurrences of `rgba(255,0,0` in `index.html`.

---

## 3. Delivery Encoding Specifications

### Master Deliverable (`*_1080p.mp4`)
- **Resolution:** `1080 x 1920` (9:16 vertical, progressive)
- **Frame Rate:** `30 fps` (or `60 fps` matching source) Constant Frame Rate (`-fps_mode cfr`, `r_frame_rate == avg_frame_rate`)
- **Video Codec:** H.264 (`libx264`, `-profile:v high -level 4.2 -pix_fmt yuv420p`)
- **Quality & Rate Cap:** `-crf 16 -maxrate 20M -bufsize 40M` (8–16 Mbps typical; safely below Meta's 25 Mbps ceiling)
- **Colorimetry:** Explicit SDR BT.709 (`-colorspace bt709 -color_primaries bt709 -color_trc bt709`)
- **Audio:** `AAC-LC`, `256 kbps`, `48 kHz`, stereo (`2 ch`), integrated `-14.0 LUFS`, true peak `<= -1.5 dBTP`
- **Streaming Atom:** `-movflags +faststart` (`moov` atom at file start)

### Phone Review Copy (`*_phone_720p.mp4`)
- `720 x 1280` (`scale=720:1280:flags=lanczos`), `libx264 -crf 26 -pix_fmt yuv420p`, `BT.709`, `AAC 128k 48kHz`, `+faststart`.

---

## 4. EBU 4-Layer Two-Tier QA Pass/Fail Matrix

| Tier / Layer | Tool | Hard Pass Criteria |
|---|---|---|
| Wrapper & Bitstream | `ffprobe` (`verify_media.py`) | Exact `1080x1920`, `30/1` CFR, `yuv420p`, `h264` + `aac`, `BT.709`, `+faststart`, duration within `±0.2 s` of EDL |
| Baseband Audio | `ebur128`, `silencedetect` | Integrated loudness `-14.0 ± 1.5 LUFS`, True Peak `<= -1.0 dBTP` (target `-1.5 dBTP`), no unintended silence `>= 1.5 s` |
| Baseband Picture | `blackdetect`, `freezedetect` | Zero black segments `>= 0.25 s` (especially final 0.4 s loop tail), zero unintended freezes `>= 1.5 s` |
| Semantic & Aesthetic (VLM) | `contact_sheet.py` (`3x2` / `4x4` + `--cuts`) | Zero safe-zone breaches, zero face occlusion, **authentic viral Reels/Shorts typography** (2–3 word rhythmic pop subtitles with crisp dark outline/shadow + inline highlight, ZERO bulky SaaS/AI bordered boxes or top pill widgets), crisp native Devanagari/Gurmukhi fonts, centered crops, clean cut boundaries |

---

## 5. Viral Reels & YouTube Shorts Typography Standard (Anti-AI-Template Rule)

- **NEVER make Reels look like an HTML dashboard or AI slide deck:** Do NOT wrap subtitles in bulky dark rounded glassmorphism cards (`border-radius: 24px`, gold borders, `box-shadow`), floating top pill badges, CSS polaroid widgets, or slow ghostly `filter: blur()` text fades.
- **Default Viral Style (CapCut / Instagram Edits / Shorts Native):**
  - **2–3 word rhythmic pop subtitles** (`Noto Sans Devanagari 800`, `60–68 px`, centered lower-safe band `y=1215..1400`, `left: 52px; right: 112px`).
  - Crisp legibility **without boxes**: `-webkit-text-stroke: 10px rgba(10,8,6,0.90); paint-order: stroke fill;` + layered tight drop shadow + subtle invisible bottom gradient scrim, plus **1 inline keyword highlight** (`#FFE066`).
  - Snappy spring pop (`scale: 0.86 -> 1.0`, `0.13 s`, `back.out(2.2)`) with instant clean cut-outs into the next chunk so footage breathes edge-to-edge.
