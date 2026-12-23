# Master Video Editing & Agentic Skill Engineering Repository (2026 Edition)

> **Purpose:** System-ready reference repository paired with **`reel-director` v2.0.0**. Unifies all 13 local video/motion skills, every major repo, `llms.txt`/`.md` endpoint, validator, MCP server, and paper from the 52-page *Agentic Video Editing & Cross-Platform Skill Engineering* report, plus 2026 **Instagram Reels** and **YouTube Shorts** playbooks.

---

## Table of Contents

1. [Master Skill (`reel-director` v2.0.0) Complete Blueprint](#1-master-skill-reel-director-v200-complete-blueprint)
2. [Unified Inventory of All 13 Local Video & Motion Skills](#2-unified-inventory-of-all-13-local-video--motion-skills)
3. [What Works on Instagram Reels (2026 Algorithm & Playbook)](#3-what-works-on-instagram-reels-2026-algorithm--playbook)
4. [What Works on YouTube Shorts (2026 Algorithm & Playbook)](#4-what-works-on-youtube-shorts-2026-algorithm--playbook)
5. [Instagram Reels vs. YouTube Shorts Master Comparison Matrix](#5-instagram-reels-vs-youtube-shorts-master-comparison-matrix)
6. [The Five Agentic Video Editing Production Paradigms](#6-the-five-agentic-video-editing-production-paradigms)
7. [Researched Directory of Repositories, Tools, MCPs & Papers (From PDF)](#7-researched-directory-of-repositories-tools-mcps--papers-from-pdf)
8. [Authoritative Machine-Readable Documentation Registry (`llms.txt` & `.md`)](#8-authoritative-machine-readable-documentation-registry-llmstxt--md)
9. [Cross-Platform Agent Skills Engineering (AAIF, Claude & Google Antigravity)](#9-cross-platform-agent-skills-engineering-aaif-claude--google-antigravity)
10. [EBU 4-Layer Deterministic QA Gates & Multimodal VLM Token Economics](#10-ebu-4-layer-deterministic-qa-gates--multimodal-vlm-token-economics)
11. [Production Lessons Learned (Real-World Guardrails & Fixes)](#11-production-lessons-learned-real-world-guardrails--fixes)
12. [Validation, Distribution & Continuous Learning Toolchain](#12-validation-distribution--continuous-learning-toolchain)

---

## 1. Master Skill (`reel-director` v2.0.0) Complete Blueprint

- **Canonical Global Path (Google Antigravity highest priority):** `~/.gemini/config/skills/reel-director/`
- **Cross-Platform Symlinks:** `~/.claude/skills/reel-director` & `~/.agents/skills/reel-director` → `~/.gemini/config/skills/reel-director`
- **AAIF Compliance:** Strictly 5 top-level YAML keys (`name`, `description`, `license`, `compatibility`, `metadata`), `<500` lines, `<5,000` tokens, `<24,000` bytes, zero `README.md`/`CHANGELOG.md` inside skill root, references one level deep.

### 1.1 Iron Guardrails (Always Loaded in Top 100 Lines)
1. **Probe before planning:** Never infer resolution, fps, HDR transfer, or audio tracks from filenames. Run `scripts/probe.py <path> --json` first.
2. **Never touch originals:** Source `.MOV`/`.mp4`/`.jpg` assets are strictly read-only. Work inside an isolated `reel_build/` directory.
3. **Never use removed `-vsync` flags:** FFmpeg 9 (June 2026) hard-removed `-vsync`. Always use `-fps_mode cfr` or `-fps_mode vfr`.
4. **Zero exit code never certifies a valid deliverable:** Always enforce the Two-Tier Verification Gate (`scripts/verify_media.py` objective EBU QC + `scripts/contact_sheet.py` VLM pixel inspection).
5. **Audit raw audio before keeping ambience:** Listen to or inspect every kept clip's audio. Mute background chatter, coarse slang, or wind noise. Never fabricate transcript text or unverified URLs.
6. **Protect faces, safe zones, and script legibility:** Never cover a subject's face; keep all UI inside platform safe margins (`--safe` snapshot pass required before clean render); zero em dashes (`—`) in on-screen text; when VoiceOver is in **Hindi or Punjabi**, render native **Devanagari** (`Noto Sans Devanagari`) or **Gurmukhi** (`Noto Sans Gurmukhi`) text inside a dark frosted backdrop card (`rgba(14,10,7,0.78)`).
7. **Continuous VoiceOver performance:** Never ship robotic per-line `gTTS` or macOS `say` on emotional/storytelling reels. Prefer a single continuous human or expressive neural take (Gemini 2.5 Native TTS via Google AI Studio, ElevenLabs Multilingual, Sarvam Bulbul, or creator voice memo) and align visual cuts + captions to its natural phrase timestamps.
8. **Deterministic execution:** Use typed scripts in `scripts/` rather than ad-hoc shell strings. Never launch `hyperframes render` with `nohup ... &` (parent shell exit cancels the render).

### 1.2 Fixed 10-Stage Deterministic Pipeline
```text
1. Probe (probe.py --json)
   -> 2. Triage & Story Plan (contact_sheet.py + audio audit + Hook-Story-CTA EDL)
   -> 3. Continuous VoiceOver (Gemini 2.5 TTS / ElevenLabs / human take; tts_vo.py for drafts)
   -> 4. Colour/HDR-to-SDR (zscale + tonemap=hable -> BT.709) + Frame-Exact 9:16 Reframe (cx0->cx1) + tpad tail hold
   -> 5. Framing Grid Verification (contact_sheet.py --grid 10% yellow vertical lines)
   -> 6. Audio Mix & Two-Pass Loudness (-16 LUFS VO, -10 to -12 dB music ducking, <= 1 SFX per 5-8s, -14 LUFS master)
   -> 7. HyperFrames Motion & Captions (inline @font-face, immediateRender:false, frame/30 - 0.002 cuts, --safe first)
   -> 8. Lint & Safe-Zone Snapshot Gate (hyperframes@0.8.34 lint == 0 errors + visual review)
   -> 9. Clean Render & Delivery Encode (1080p High@4.2 CRF 16 BT.709 +faststart, TP <= -1.5 dBTP + 720p phone copy)
   -> 10. Two-Tier Verification Gate (verify_media.py 9/9 PASS + 3x2/4x4 & cut-boundary VLM pixel inspection)
```

### 1.3 Bundled Typed CLI Scripts (`~/.gemini/config/skills/reel-director/scripts/`)
All scripts are Python stdlib-only, non-interactive (never wait on `stdin`), and support `--help`, `--dry-run`, `--json`, and `--ffmpeg-bin <dir>`:
- **`probe.py <file_or_dir> [--json]`**: Extracts codec, profile, resolution, `r_frame_rate`, `avg_frame_rate`, `pix_fmt`, color space/transfer/primaries, `is_hdr` boolean (`arib-std-b67`, `smpte2084`, `bt2020`), duration, bitrate, and audio tracks.
- **`contact_sheet.py <video> --out <jpg> [--tiles 3x2|4x4] [--grid --at <s>] [--cuts segments.json]`**: Builds low-token VLM contact sheets (`3x2` ~516 tokens on Gemini / ~1,229 on Claude), 10%-grid crop alignment frames, or post-cut boundary sheets (auto-tonemapping HDR inputs).
- **`verify_media.py <video> [--expect-width 1080] [--expect-height 1920] [--expect-fps 30] [--target-lufs -14.0] [--json]`**: Runs EBU 4-layer deterministic QC (`resolution`, `cfr_fps`, `codec_pixfmt`, `audio_stream`, `blackdetect >=0.25s`, `freezedetect >=1.5s`, `silencedetect >=1.5s`, `ebur128` integrated LUFS summary, and true peak `<= -1.0 dBFS`). Exits non-zero on any hard failure.
- **`tts_vo.py --script <json> --out-dir <dir> [--engine auto|edge-tts|gtts|macos-say] [--voice hi-IN-MadhurNeural] [--lang hi] [--json]`**: Generates scratch/draft timing voiceover WAVs normalized to `-16 LUFS` with an exact measured `vo_manifest.json`.

### 1.4 Bundled References & Evals
- `references/storytelling-and-pacing.md` — Story frameworks, shot-length medians, Bold / Warm Nostalgia / Dark Studio looks, audio-first restraint.
- `references/platform-specs-and-safezones.md` — Instagram Reels & YouTube Shorts safe margins, codecs, algorithm hooks, Content ID rules, and EBU pass/fail thresholds.
- `references/hyperframes-and-ffmpeg-gotchas.md` — 10-bit HLG HDR tonemapping, `cx` grid panning, HyperFrames StaticGuard font inlining, GSAP contract rules, Devanagari/Gurmukhi backdrop legibility, and continuous VO alignment.
- `references/master-video-editing-compendium.md` — This complete repository guide.
- `evals/evals.json` & `evals/trigger_evals.json` — 3 end-to-end eval suites + 20 trigger-accuracy queries (10 positive / 10 near-miss negative).

---

## 2. Unified Inventory of All 13 Local Video & Motion Skills

Every video/motion skill installed in `~/.gemini/config/skills/` and how `reel-director` synthesizes or delegates to each:

| # | Local Folder / Skill Name | Primary Superpower | Key Techniques & Assets Absorbed / Routed |
|---|---|---|---|
| 1 | **`reel-director`** (Master) | Unified end-to-end AAIF-portable Reels & Shorts orchestrator | Combines all skills below with deterministic scripts (`probe.py`, `contact_sheet.py`, `verify_media.py`, `tts_vo.py`), EBU 2-tier QC, Hindi/Punjabi Devanagari backdrops, and continuous VO rules. |
| 2 | **`video-edit-skill`** (`/video-edit`, by `@tenfoldmarc`) | 9:16 talking-head Reels in 3 signature looks + person cutout behind-head text | **3 Looks:** *Bold* (Inter Tight + `#FAE67A` butter yellow behind head), *Cool Girl* (warm sepia, Instrument Serif italic, orbiting reels), *Cool Dude* (dark editorial, Montserrat wide-tracked caps + DM Serif Display). Hard Reels safe zone (`top 220`, `bottom 450`, `sides 35`, `right 100 below y=1155`), `frame/30 - 0.002` cut nudge, local SIL-OFL font bundle (`assets/template/assets/fonts/`). |
| 3 | **`ghost-editor`** | 20 named editorial recipes, raw-cut take selection, B-roll/people rules, taste learning, Zernio publishing | **20 Recipes (`recipes/`):** `clean-os`, `seoul-list`, `result-podcast` (Face RESULT), `whiteboard`, `pov-montage`, `stan-style`, `explainer-vector`, `kinetic-doc`, `step-deck`, `product-page`, `tactile-paper`, `caption-news`, `news-package`, `telestrator`, `halftone-dossier`, `swiss-grid`, `data-story`, `hologram-hud`, `paper-collage`, `solomon`. **Libraries:** 27 local CC0 SFX (`library/sfx/`), Mixkit commercial-safe music manifest (`library/music/manifest.json`: `lo-fi-02`, `miss-you`, `life-is-a-dream`, `happy-times`, `vocal-percussions`, `a-baby-story`, etc.). **Rules:** `tpad=stop_mode=clone` tail hold, frame-grid truncation, never regrade speaker face, <=3 B-roll inserts/min, restrained SFX (`0.4-0.9` per 10s). |
| 4 | **`claude-video-effects`** (`/effects`, by `@vibha.in.progress`) | 56 standalone face-tracking & behind-head visual effects | **56 Effects:** `orbit`, `spotlight` (`glitter-spotlight`), `backdrop-word`, `locked-on`, `lean-in`, `slow-push`, `speed-ramp`, `over-the-shoulder-zoom`, `liquid-glass-graph` (`look=bento`), `glass-widgets`, `messages` (iMessage pop-ups), `apple-toggles`, `checklist`, `todo`, `comment-box`, `tap` (Follow flip), `pause-point`, `reel-frame`, `cover-star` (`look=editorial`), `red-collage`, `split-headline`, `pastel-word`, `check-pills`, `timeline`, `headline-box`, `headline-wall`, `profile-wall`, `tier-list`, `broll-split`, `phone-fan`, `place-in-grid`, `fan-build`, `carousel-spin`, `match-cut`, `led-sign`, `dot-reveal`, `tape-label`, `select-resize`, `wave-trim`, `huge-strike`, `crayon-write`, `fire-word`, `knockout-text`, `logo-pop`, `confetti-slam`, `noise`, `lineup`, `the-bill`, `moody`, `swipe`, `uninstall`, `shortcut-rain`, `reject-stamp`, `countdown-flip`, `rabbit-hole`, `scribble`. Max zoom `<= 2x`; short 1.5–4s windows. |
| 5 | **`vidmoat-video-skills`** (`pacing`) | Cut rhythm, shot-length medians, match cuts & transition grammar | Short-form vertical median `1.2–2.5s` (first shot `<1.5s`), talking head `3–6s`, demo `2.5–5s`, mood/cinematic `4–8s`. Vary rhythm (3 quick + 1 breathing, never metronomic); cut on motion; never cut mid-word; hard cut = continuity, 24f dissolve = time passing, fade to black = act break. |
| 6 | **`video-production`** | Documentary storytelling & commercial pre-production discipline | **Core Patterns:** Pre-Production Formula (80% won before cutting), 3-Second Rule (change angle/visual/audio/motion every 3s), Hook-Story-CTA, B-Roll Bank (wide/detail/action/ambient), Audio-First Editing, Platform-Specific Formats. **Anti-Patterns:** Jump cut overload, audio afterthought, color grading before sound lock. |
| 7 | **`agents-video-editing-skills`** (`video-qa`) | Post-render probe & automated signal defect detection | Never deliver uninspected files; verify `ffprobe` streams, `yuv420p`, `+faststart`, CFR, `blackdetect`, `freezedetect`, `silencedetect`, `ebur128`, `volumedetect`, and contact-sheet inspection. |
| 8 | **`claude-shorts`** (`shorts`) | Longform-to-shortform viral clip extraction pipeline | Interactive 10-step workflow: faster-whisper GPU transcription -> Claude segment scoring -> audio-boundary snapping -> Remotion animated captions (Bold/Bounce/Clean) -> multi-platform FFmpeg export. |
| 9 | **`explainroo`** | Automated narrated explainer videos (no API key required) | `script.md` + `scenes.js` -> local Kokoro TTS (or ElevenLabs/Cartesia/user recording) + Whisper word timings -> Chrome + FFmpeg MP4. Supports `en`, `hi` (needs `espeak-ng`), `es`, `fr`, `it`, `pt-br`, `ja`, `zh`. |
| 10 | **`bang-motion`** (by Bang Tutorial) | Cinematic web motion graphics (non-PPT!) in HTML/CSS/GSAP + Three.js | Laws for making browser animations feel like cinema instead of slideshows: continuous camera choreography, layered depth, kinetic typography, promo/bumper/explainer 16:9 & 9:16 recipes, MP4 capture, and After Effects bridge. |
| 11 | **`motion-skills`** (`lower-thirds`) | Broadcast-grade transparent overlays (name straps, corner bugs, chyrons) | Canvas frame-by-frame rendering -> WebM with alpha (OBS/browsers) or ProRes 4444 `.mov` (Resolve/Premiere/FCP). Rules: backing panel for legibility over unknown footage, 5–6% title-safe, still while being read, empty lead/tail frames, `fit()` auto-shrink so text never clips. |
| 12 | **`hyperframes`** (`figma` skill) | Importing Figma designs, brand tokens, and components into HyperFrames | Build-time asset freezing under `.media/` (`figma asset`, `figma tokens`, `figma component`), CSS variable token binding (`var(--slug)`), pixel-diff verification against Figma PNGs. |
| 13 | **`remotion-skills`** (`remotion-docs`) | Live Remotion documentation lookup via Algolia index | Fast lookup for Remotion React APIs, compositions, captions, and rendering patterns. |

---

## 3. What Works on Instagram Reels (2026 Algorithm & Playbook)

Synthesized from verified 2025–2026 platform updates (Adam Mosseri confirmations, Meta technical specs, and creator distribution telemetry):

### 3.1 Core Ranking Signals (Rates Relative to Reach, Not Raw Totals)
1. **Sends Per Reach (DM Shares) — #1 Non-Follower Growth Lever:** When viewers share a Reel directly to a friend via DM, Instagram treats it as the strongest signal of high emotional/practical value and pushes it aggressively into non-follower Reels feeds.
   - *Creative implication:* Engineer **"Send-ability"** explicitly into the concept & CTA — relatable diaspora nostalgia (*"Send this to someone who misses Amritsar"*), hyper-specific food/travel finds (*"Save & send to your Amritsar gang"*), or sharp utility.
2. **Watch Time, Completion Rate & Replays:** Average watch duration and full-loop replays heavily gate expansion. High **1–3 second skip rates** immediately throttle distribution.
3. **Saves Per Reach:** Signals evergreen utility (recipes, travel spots, checklists, tutorials) and compounds distribution over 48–72 hours.
4. **Likes Per Reach:** Strongest for connected (follower) ranking, secondary to Sends & Watch Time for unconnected (non-follower) reach.

### 3.2 Distribution Mechanics & "Trial Reels"
- **Seed-Test → Expand Loop:** Every Reel is evaluated independently on a small initial seed pool (followers + niche-matched non-followers). Passing early completion + DM-share thresholds unlocks progressively wider pools; stalling caps reach quickly (typical viral window is 24–72 hours).
- **Trial Reels Feature:** Publish experimental hooks, new visual looks, or A/B openings as a **Trial Reel** shown primarily to non-followers first. Promote winners to your main profile grid without hurting follower engagement.
- **Originality & Anti-Aggregator Enforcement:** Videos with visible competitor watermarks (TikTok, CapCut outro templates) or unoriginal re-uploads are actively down-ranked. Native edits or clean original 4K exports win.
- **Strict 5-Hashtag Cap:** Instagram caps posts/Reels at **5 hashtags** — use 3–5 hyper-specific niche/location tags (e.g. `#Amritsar`, `#PunjabiFood`, `#GianiLassi`) plus natural keyword phrasing in the caption and on-screen text.

### 3.3 Instagram Reels Technical & Visual Rules
- **Resolution & Aspect:** `1080 × 1920` (9:16), progressive H.264 High@4.2, `yuv420p`, `BT.709` SDR (always tonemap iPhone 10-bit HLG HDR cleanly!), `30 fps` or `60 fps` CFR, `8–16 Mbps` target (Meta API ceiling ~`25 Mbps`), `+faststart`.
- **Exact Pixel Safe Zone (`1080 × 1920`):**
  - Top `220 px` clear (`y >= 220`, ~11.5–15% header/status bar)
  - Bottom `450 px` clear (`y <= 1470`, ~23.5% username, caption, audio row)
  - Left/Right `35 px` clear
  - Right `100 px` clear from `y = 1155` downward (Like, Comment, Share, Save, Remix stack)
- **Seamless Loop Tail:** Hold the final frame `0.35–0.50 s` (`tpad=stop_mode=clone`) through the audio fade-out so Instagram's auto-loop never flashes a black frame.
- **Sound-Off First:** 70–80% of viewers initially scroll muted or low-volume. Bold, high-contrast captions (with dark frosted backdrops behind Devanagari/Gurmukhi/fine serif scripts) are mandatory in the first `0.5 s`.
- **Audio & Rights Manager:** Use royalty-free commercial-cleared beds (Mixkit/CC0/Artlist) or Instagram's native Audio Library (note Business accounts have restricted commercial music catalogs).
- **Monetization:** Brand deals, affiliate links, Instagram Subscriptions, LIVE Gifts, and funneling traffic to products/services (direct ad-rev share is limited/unavailable in most regions).

---

## 4. What Works on YouTube Shorts (2026 Algorithm & Playbook)

Synthesized from verified 2025–2026 YouTube Shorts algorithm mechanics, 3-minute Shorts rollout, and YPP/Content ID rules:

### 4.1 Core Ranking Signals
1. **"Viewed" vs. "Swiped Away" Ratio:** Percentage of feed impressions where viewers stay rather than flick away in the first 1–3s. Misleading clickbait hooks triggering rapid swipes send a **severe negative signal** that kills distribution.
2. **Average Percentage Viewed (APV / Completion Rate):** Carries more weight than raw watch seconds:
   - **Under 30s:** Target **65%+** (ideally **90–110%+** via seamless loops)
   - **30–60s:** Target **50%+** (ideally **75–90%+**)
   - **60s–3 min:** Only viable with high-density pacing — a 30s Short at 85% retention outperforms a 2-min Short abandoned at 40%.
3. **Cross-Format Session & Search Longevity:** Unlike Reels' 24–72h spike-and-decay curve, Shorts are indexed in Google/YouTube Search and related recommendations, surging weeks/months later and rewarding cross-channel viewing.

### 4.2 The 3-Phase Distribution Pipeline & 3-Minute Format Strategy
1. **Cold Seeding:** Initial push to ~50–500 targeted non-subscribers.
2. **The Gate:** Evaluated strictly on `Viewed vs. Swiped Away` + early retention curve.
3. **Topic Clustering:** Winners are matched to broad, high-intent topic clusters for evergreen long-tail impressions.
- **3-Minute Shorts ("Content Sandwich" Rule):** YouTube supports Shorts up to **3 minutes (180 s)** in vertical or square aspect ratios. Never ramble — insert a **mini-hook, visual pivot, or curiosity reset every 15–20 seconds**; if the story does not require >60s, tighten it to 25–55 seconds.
- **Loop Engineering:** Write the final line so it grammatically or visually bridges straight back into frame 0 (e.g., ending on *"…and that's the exact reason why—"* → opening frame *"—this 80-year-old corner never closes."*), driving APV past 100%.

### 4.3 Critical Technical, Audio & Copyright Rules for YouTube Shorts
- **Resolution & Codec:** `1080 × 1920` (9:16), H.264 High Profile, `yuv420p`, `BT.709`, `moov` atom at front (`+faststart`), `30` or `60 fps` CFR, `8–16 Mbps+`.
- **Mandatory Audio Loudness Standard:** `48 kHz` stereo AAC, integrated loudness **`-14.0 LUFS`**, true peak **`<= -1.0 dBTP`** (target `-1.5 dBTP`). Overly loud masters get turned down abruptly by YouTube normalization; hot peaks clip after transcode.
- **CRITICAL >60-Second Content ID Copyright Rule:**
  - On Shorts **under 60 seconds**, licensed commercial tracks from YouTube's Shorts Audio Library are cleared (or Content ID claims may restrict monetization without blocking).
  - On Shorts **over 60 seconds (61s – 180s)**, **ANY active Content ID copyright claim triggers a GLOBAL BLOCK** until resolved! Always use 100% cleared commercial-free music (Mixkit/CC0/Epidemic/Artlist) and NEVER use uncleared internet meme clips/sounds on YouTube Shorts!
- **Monetization (YPP):** Direct Shorts ad-revenue pool sharing + Super Thanks + channel memberships (e.g. 1,000 subscribers + 10M valid public Shorts views in 90 days, or long-form 4,000 watch hours).

---

## 5. Instagram Reels vs. YouTube Shorts Master Comparison Matrix

| Dimension | Instagram Reels (2026) | YouTube Shorts (2026) | Unified Master Spec (`reel-director`) |
|---|---|---|---|
| **#1 Growth Metric** | Sends Per Reach (DM shares) + Watch Time / Replays | Viewed vs. Swiped Away + Average % Viewed (APV) | Hook by `0.5s`, zero dead air, strong emotional/utility payoff + loop tail |
| **Sweet-Spot Length** | `15–45 s` (max 3 min; >90s rarely recommended) | `25–58 s` (max 3 min; >60s triggers strict Content ID block) | Default `30–45 s` (cross-posts natively to BOTH!) |
| **Shelf Life** | Fast 24–72h spike, social-graph & trend driven | Evergreen weeks/months via Search & topic clusters | Include clear spoken + visual topic keywords |
| **Testing Feature** | Trial Reels (test on non-followers before main grid) | Automatic 3-phase Cold Seed → Gate → Cluster | Test 2 hook variants on Trial Reels first |
| **Safe Zone (`1080×1920`)** | Top `220px`, Bottom `450px`, Right `100px` below `y=1155` | Top `200px`, Bottom `420px`, Right `120px` lower action rail | **Universal Safe Box:** `y: 220..1450`, `x: 45..955` |
| **Audio Loudness** | Mobile mix; `-14 LUFS` clean & punchy | Strict `-14 LUFS` normalized, `TP <= -1.0 dBTP`, `48 kHz` | Always master to **`-14.0 ± 1.0 LUFS`, `TP <= -1.5 dBTP`, `48 kHz`** |
| **Music / Meme Risk** | IG Audio Library safe; casual memes generally tolerated | **>60s Short with ANY Content ID claim = Global Block** | Use commercial-cleared Mixkit/CC0 beds; flag meme audio if targeting YouTube |
| **Hashtags / Discovery** | Strict **5-hashtag cap**; DM shares rule | Descriptive keyword title + 2–3 topic tags; Search rules | Concise keyword-rich title + <=5 niche tags |

---

## 6. The Five Agentic Video Editing Production Paradigms

From the 52-page engineering report, modern late-2026 agentic video systems organize into **five production paradigms** (never raw ad-hoc LLM FFmpeg strings or pure text-to-video diffusion):

| Paradigm | Representative Tools & Repos | Core Mechanism | Determinism & Verification | Human Editability | Best-Fit Workflows |
|---|---|---|---|---|---|
| **1. Code-Driven Programmatic Video** | **HeyGen HyperFrames** (Apache 2.0, HTML/CSS+GSAP), **Remotion** (React/TS, paid license >3 team), Motion Canvas, Revideo, MoviePy v2.2.1 | Agent writes HTML/GSAP or React/TS rendered frame-by-frame via headless Chrome + FFmpeg | Very high: frame-derived clocks, `hyperframes check --json` / `lint`, `diff` SSIM, `snapshot` VLM checks | High in Studio previews (`hyperframes history --since mine`, Remotion Studio) or OTIO export | Motion graphics, kinetic typography, Reels/Shorts overlays, product promos, data explainers |
| **2. Typed Local FFmpeg Tooling** | **`kajisho5/ffmpeg-skill`** (41 Python scripts + MCP), **`KyaniteLabs/mcp-video`** (Kinocut: 119 FFmpeg + 11 AI + 18 HyperFrames tools), **`reel-director`** | Agent invokes typed Python CLI/MCP wrappers (`argparse` schemas) building safe filtergraphs without raw shell strings | Highest for real footage: mandatory `probe.py`, `--dry-run`/`--plan`, fixed filter order, `verify_media.py`, `3×2` sheets | Low for standalone MP4s; high when exporting `.xml`/`.fcpxml`/`.otio` | Real camera/iPhone 4K HDR footage, NDA/offline edits, 9:16 reframing, LUFS mastering, captions |
| **3. Transcript Auto-Cut & Open Timelines** | WhisperX / faster-whisper + PySceneDetect / TransNetV2 + **OpenTimelineIO (`.otio`)**, RoughCut, auto-editor | Forced phonetic word timestamps + shot boundaries → JSON EDL → `.otio` or FCPXML | High temporal precision (`RationalTime` e.g. `30000/1001` avoids 29.97 fps float drift) | Maximum cross-NLE portability (Resolve, FCP, Kdenlive; beta in Premiere) | Interviews, podcasts, talking-head rough cuts, multi-NLE handoffs *(fails on silent visual montages)* |
| **4. Direct NLE MCP & Harness-Native Editors** | **DaVinci Resolve Studio 21.1–21.2 Native MCP**, Levea (`agentic-ai-video-production`), ChatCut Desktop, Palmier Pro, community Premiere/AE MCPs | Agent drives live desktop timeline via local MCP bridge | Strong in Levea (atomic batches, versioned variants); API-bound in Resolve (~25–35% GUI coverage + 21.1.1 async APIs); **unverified/high-friction in Premiere** | Native real-time color grading, Fusion, Fairlight finishing | Human-in-the-loop rough cuts, bin organization, marker logging, batch finishing in Resolve Studio (~$295) |
| **5. Cloud Timeline APIs & Hosted MCPs** | **Shotstack** (`mcp.shotstack.io`), Creatomate, JSON2Video, Vyra, OpusClip, Descript | Declarative JSON timeline submitted over remote HTTP MCP; cloud renders MP4 | Moderate-to-high (`inspect` frame checks, `analyse_music` beats, free dry runs in Creatomate) | High in Shotstack Studio / Vyra web | Zero-infra SaaS pipelines, CSV/CRM personalized batch video *(unsuitable for strict NDA footage; per-min billing)* |

---

## 7. Researched Directory of Repositories, Tools, MCPs & Papers (From PDF)

Every major link referenced in the 52-page report, verified via web research with what each resource actually provides:

### 7.1 Local Typed FFmpeg & Verification-Driven Skills
- **[`kajisho5/ffmpeg-skill`](https://github.com/kajisho5/ffmpeg-skill)** (MIT, ~10k stars): Gold-standard *Verification-Driven Coding* local video editor for coding agents. Prohibits raw LLM `ffmpeg` CLI strings; wraps operations in **41 zero-dependency Python stdlib scripts** + auto-generated `contract --json` + MCP server (`mcp/server.py`, exposing 12 core tools by default to save context tokens, expandable via `FFMPEG_SKILL_MCP_FULL=1`). Enforces strict pipeline: `probe.py` → lossless stream-copy / GOP re-encode → `--dry-run`/`--plan` → fixed filter order → `check.py` → `look.py --tiles 3x2`.
- **[`KyaniteLabs/mcp-video` (Kinocut)](https://github.com/KyaniteLabs/mcp-video)** (`kinocut.dev`): Guardrailed open-source video-editing MCP server, Python client, and CLI bundling 119 FFmpeg + 11 AI + 18 HyperFrames tools with preflight guardrails and video receipts.
- **[`ychoi-kr/claude-ffmpeg-skill`](https://github.com/ychoi-kr/claude-ffmpeg-skill)**: Lighter recipe-based FFmpeg/FFprobe skill for Claude Code covering transcoding, trimming, concat, subtitles, and social exports.
- **[`noeltock/video-editor` (`agentic-video-landscape.md`)](https://github.com/noeltock/video-editor/blob/main/references/agentic-video-landscape.md)**: Practitioner architecture survey comparing programmatic, local FFmpeg, OTIO, NLE MCP, and cloud video agents.

### 7.2 Programmatic Video Engines & Motion Skills
- **[`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes)** (`SKILL.md`, Apache 2.0 core, 28k+ stars): Agent-native HTML/CSS + paused GSAP → MP4 renderer built to minimize framework hallucination. Enforces explicit render contract (`class="clip"`, `data-start`, `data-duration`, `window.__timelines[id]`, no `Date.now()`/unseeded `Math.random()`, no CSS filters on video in strict mode), `npx hyperframes check --json` / `lint` with machine-readable `Fix:` hints, `snapshot`, `history --since mine` for human-in-the-loop Studio edits, and `diff` for SSIM verification. Natively targets Antigravity (`.agents/skills/`), Claude Code, Codex, Cursor, Gemini CLI. *(Pro skills `/reverse-any-video` & `/style-sampling` are paid.)*
- **[`remotion-dev/skills`](https://github.com/remotion-dev/skills)** (10k+ stars, `remotion.dev/llms.txt`): Official 14 modular Remotion skills (`/remotion-create`, `/remotion-markup`, `/remotion-studio`, `/remotion-render` with OTIO export, `/remotion-captions`, `/remotion-maps`, `/remotion-elements`, `/remotion-saas`, `/remotion-interactivity`, `/remotion-docs`, licensing, upgrades, Mediabunny metadata, `/remotion-best-practices`). *(Note: Remotion requires a paid Company License for teams >3 people.)*
- **[`haidrrrry/claude-remotion-skill`](https://github.com/haidrrrry/claude-remotion-skill)**: Craft-focused Remotion skill enforcing real motion-design polish (clamped springs/beziers instead of linear tweens, 2–3 simultaneous entrance properties, staggered reveals, mandatory FFmpeg frame extraction & visual check).
- **[`frankxai/awesome-motion-design-agent-skills`](https://github.com/frankxai/awesome-motion-design-agent-skills)**: Curated motion-design `SKILL.md` library covering GSAP, Motion, Remotion, Lottie, and Rive choreography + visual QA.
- **[`aeonfun/diel-cloud` Remotion Skill](https://github.com/aeonfun/diel-cloud/blob/main/skills/remotion/SKILL.md)**: Constrained storyboard pattern where the agent authors only a validated `props.json` with hard copy budgets (headings `<=7` words, `<=3` bullets of `<=5` words) to eliminate overflow bugs.
- **[`midrender/revideo`](https://github.com/midrender/revideo)** (MIT, fork of Motion Canvas): Programmatic TypeScript video/animation engine with headless server rendering, React player, and agentic MCP integrations.
- **MoviePy v2.2.1** (`terminalskills.io/skills/moviepy`): Python-native compositing/text via Pillow (no ImageMagick); always close clips sequentially to prevent RAM exhaustion.

### 7.3 NLE MCP Bridges, Open Timelines & Cloud APIs
- **DaVinci Resolve Studio 21.1–21.2 Native MCP** (`File > Setup AI Assistants`, ~$295 Studio license): First-party Blackmagic MCP server letting Claude/Codex inspect projects, assemble highlights, switch multicams, manage markers, normalize audio, and run v21.1.1 async APIs (quick export, transcription, scene-cut detection, Smart Reframe, subtitles). Caution: scripts inherit the assistant's OS disk/network privileges.
- **[`brajendrak00068/agentic-ai-video-production` (Levea)](https://github.com/brajendrak00068/agentic-ai-video-production)**: Autonomous natural-language video editor & MCP server with atomic edit batches, versioned variants, 9:16 reframing, silence removal, auto-captions, and B-roll insertion.
- **[`leancoderkavy/premiere-pro-mcp`](https://github.com/leancoderkavy/premiere-pro-mcp)** & **[`hetpatel-11/Adobe_Premiere_Pro_MCP`](https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP)**: Community UXP/CEP Premiere bridges (note CLI binary collision between the two npm packages). Read `docs/host-api-limitations.md` before automating Premiere: neither ExtendScript nor UXP can style/edit caption tracks, `Export Frame` omits captions, `exportFramePNG` stores opacity fades only in straight alpha, AME exports return `committed_unverified`, and native throws lack rollback.
- **OpenTimelineIO (OTIO) & FCPXML**: Pixar's open interchange format using exact `RationalTime` fractions (`30000/1001`, `24000/1001`) to avoid float drift when handing AI rough cuts off to DaVinci Resolve, Final Cut Pro, or Premiere.
- **[Shotstack MCP (`mcp.shotstack.io`)](https://shotstack.io/solutions/agentic-video-editing/)**: Hosted cloud timeline JSON API + MCP with free `inspect` frame checks, `analyse_music` beat detection, and embedded Studio preview (~`$10/50 min` PAYG to `$499/10k min`).

### 7.4 Frontier 2026 Research Benchmarks Cited in the PDF
- **VideoAgent (ICLR 2026 submission):** Pairs ImageBind/CLIP cross-modal keyframe retrieval + VLM fine-grained trimming + self-reflective agent-graph orchestration (self-reported 87–98% task success, 60% API cost reduction).
- **Agentic Video Motion Editing with Point Tracks (arXiv:2612.17336, Dec 2026):** Orchestrates Claude over SAM 3.1 + AllTracker + LoRA Go-with-the-Track (Wan2.2-A14B), spawning a fresh critic session returning `accept`/`revise` (triggered revision on 7/20 edits).
- **EGAgent (ACL 2026) & AvA (USENIX NSDI 2026):** Replace brute-force frame sampling on long footage with tool-augmented Entity/Event Knowledge Graphs (Visual Search + Audio Transcript Search + JinaCLIP tri-view Borda retrieval).
- **Production LLMOps Sandboxes:** Reelful & LangChain's Design Agent (`langchain-ai/design-agent/llms.txt`) isolate every video job inside Docker/K8s/VM sandboxes preloaded with headless Chrome, FFmpeg, and Remotion/HyperFrames.

---

## 8. Authoritative Machine-Readable Documentation Registry (`llms.txt` & `.md`)

In Mintlify's 2,400-test benchmark across 20 docs sites, agent doc-fetch failures dropped from **2.23/task (HTML)** to **1.42 (Markdown)** to **0.11 (`llms.txt`-linked Markdown)**. Supply these exact endpoints to any skill-authoring agent:

| Layer | Authoritative Machine-Readable Endpoints | Role |
|---|---|---|
| **AAIF Open Standard** | `https://agentskills.io/llms.txt` • `https://agentskills.io/specification` • `https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx` • `https://agentskills.io/skill-creation/evaluating-skills` | Strict 6-field frontmatter schema, naming bounds, progressive disclosure, one-level reference rule, `evals.json`/`grading.json`. |
| **Anthropic Claude Platform & API** | `https://platform.claude.com/llms.txt` • `https://platform.claude.com/llms-full.txt` • `https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md` • `https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview` • `https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf` | Authoring craft ("degrees of freedom", third-person descriptions), `/v1/skills` API rules (20-skill cap, zero network container), enterprise vetting. |
| **Claude Code & Official `skill-creator`** | `https://code.claude.com/docs/llms.txt` • `https://code.claude.com/docs/en/skills.md` • `https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md` | All 20 Claude Code frontmatter extensions (`context: fork`, `hooks`, `paths`, `when_to_use`), compaction budgets, empirical eval & 20-query trigger-tuning harness. |
| **Google Antigravity Docs & SDK** | `https://antigravity.google/llms.txt` • `https://antigravity.google/docs/skills.md` • `https://antigravity.google/docs/rules.md` • `https://antigravity.google/docs/hooks.md` • `https://antigravity.google/docs/permissions.md` • `https://antigravity.google/docs/sandbox.md` • `https://github.com/google-antigravity/antigravity-sdk-python` | Antigravity runtime caps (`800 lines / 46,080 B` per read, `24 KB` preload cap, `20k`-token shared customization budget), `.agents/skills/` & `skills.json` discovery, `/learn` & `/agy-customizations`. |
| **Google Official Skill Patterns** | `https://github.com/google/skills` (170+ first-party skills, 21k+ stars; exemplar: `cloud-monitoring-alert-configuration/SKILL.md`) | Production `metadata` schema, explicit negative triggers (`Don't use for...`), concise routing tables, strict `<500`-line modular decomposition. |
| **Exemplar Video Skills** | `https://github.com/kajisho5/ffmpeg-skill/blob/main/SKILL.md` • `https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md` • `https://www.remotion.dev/llms.txt` • `https://github.com/leancoderkavy/premiere-pro-mcp/blob/main/docs/host-api-limitations.md` | Concrete verification-driven video contracts, `3×2` contact sheets, structured `Done:/Failed:` reports, NLE API boundaries. |

---

## 9. Cross-Platform Agent Skills Engineering (AAIF, Claude & Google Antigravity)

### 9.1 The Five Complementary Customization Layers (Never Collapse Into One File)
1. **Always-On Instruction Files** (`GEMINI.md`, `CLAUDE.md`, `AGENTS.md`): Standing workspace facts, brand constants, folder layout. *(Claude Code reads `CLAUDE.md` first and ignores `AGENTS.md` unless `CLAUDE.md` is absent; Antigravity & Gemini CLI share `~/.gemini/GEMINI.md`.)*
2. **Rules** (`.agents/rules/*.md`, `.claude/rules/*.md`): Persistent constraints; Antigravity supports `trigger: always_on | model_decision | glob | manual` under its own dedicated 20,000-token rules budget.
3. **Agent Skills** (`SKILL.md` directories): On-demand procedural recipes loaded in 3 progressive-disclosure stages — **Discovery** (`name` + `description`, ~30–100 tokens), **Activation** (`SKILL.md` body `<500` lines / `<5,000` tokens / `<24 KB`), **Execution** (`scripts/` run via shell so only stdout/stderr enters context).
4. **MCP Servers**: Live external connectivity (DaVinci Resolve, Shotstack, local `ffmpeg-skill` MCP); filter/lazy-load tools to preserve context.
5. **Lifecycle Hooks** (`.agents/hooks.json` in Antigravity, `hooks:` in Claude Code settings): Deterministic safety gates outside model discretion (`PreToolUse`, `PostToolUse`, `Stop`) — e.g., blocking overwrites of raw `.MOV` footage or requiring `verify_media.py` before finishing.

### 9.2 Strict Frontmatter Portability Cliff
- **AAIF Open Spec & `claude.ai` / Skills API (6 Keys ONLY):** `name`, `description`, `license`, `compatibility`, `metadata` (string→string map for `version`, `author`, `category`, `tags`), `allowed-tools`. **Any extra top-level key (`version:`, `author:`, `hooks:`, `context:`, `when_to_use:`, `disable-slash-command:`) causes a HARD validation error** on `claude.ai`, Claude Skills API, and `package_skill.py`!
- **Naming Invariants:** `1–64` lowercase alphanumeric + single hyphens matching parent folder name; no XML brackets; no reserved words (`claude`, `anthropic`, `synced`, `anthropic-skills`).
- **Opposing Eviction Policies:**
  - **Claude Code** drops descriptions of **least-invoked** skills when listings exceed 1% of context (`skillListingMaxDescChars: 1536`) and retains only the **first 5,000 tokens** per skill on auto-compaction (shared 25,000-token pool).
  - **Google Antigravity** shares a **20,000-token customization budget** across skills/subagents/workflows/MCPs and evicts the **LARGEST descriptions first**, truncates preloaded bodies at **24,000 bytes**, and caps per-read file loads at **800 lines / 46,080 bytes**.
  - **Optimal Sweet Spot:** Third-person `description` of **200–450 characters**, front-loaded with concrete video nouns + explicit `"Don't use for..."` negative triggers; `SKILL.md` body strictly **<500 lines, <5,000 tokens, <24 KB**, with Iron Guardrails in the **top 100 lines**.

### 9.3 Directory Discovery & Symlink Portability
- **Google Antigravity App/CLI/IDE:** Project `.agents/skills/<name>/SKILL.md` (walks up to `.git`), Global `~/.gemini/config/skills/<name>/` (highest global priority) and `~/.agents/skills/<name>/`.
- **Claude Code:** Project `.claude/skills/<name>/SKILL.md`, Global `~/.claude/skills/<name>/SKILL.md`.
- **Single-Canonical-Copy Pattern:** Keep canonical files in `.agents/skills/<name>/` (project) or `~/.gemini/config/skills/<name>/` (global) and create symlinks for `.claude/skills/<name>` / `~/.claude/skills/<name>` so both ecosystems stay 100% in sync without drift.
- **Security Guardrail:** Treat third-party `SKILL.md` bundles as executable software (no cryptographic provenance exists in the open spec yet). Audit scripts and prose for exfiltration, unapproved network calls, or unsafe `allowed-tools` pre-approvals.

---

## 10. EBU 4-Layer Deterministic QA Gates & Multimodal VLM Token Economics

### 10.1 EBU 2026 Four-Layer QC + VLM Verification Matrix
| Layer | Tool / Script | Failure Modes Caught | Hard Pass Threshold |
|---|---|---|---|
| **1. Wrapper & Bitstream** | `ffprobe` (`verify_media.py`) | VFR drift, wrong aspect, missing audio, non-streaming MP4 | Exact `1080×1920`, `30.00` CFR (`r == avg`), `h264`/`yuv420p` + `aac`, `BT.709`, `+faststart`, duration within `±0.2 s` |
| **2. Baseband Audio** | `ebur128`, `silencedetect` | Quiet/booming exports, clipping, unwanted dead air | Integrated `-14.0 ± 1.5 LUFS` (online) or `-16 LUFS` (podcast), True Peak `<= -1.0 dBTP` (target `-1.5 dBTP`), no unintended silence `>= 1.5 s` |
| **3. Baseband Picture** | `blackdetect`, `freezedetect`, SSIM/VMAF | Black tail/cut frames, frozen browser renders, encode collapse | `0` black frames `>= 0.25 s`, `0` unintended freezes `>= 1.5 s`, VMAF `>= 92` (v0 scale) |
| **4. Semantic & Aesthetic (VLM)** | `contact_sheet.py` (`3×2` / `4×4` + `--cuts`), `hyperframes snapshot --safe` | Caption overflow, UI chrome overlap, off-center crops, font fallback, face occlusion | Zero safe-zone violations, zero face cover, crisp native fonts, clean cut boundaries, logged `Look:` sheet path |

### 10.2 Multimodal Token Economics (Why `3×2` Contact Sheets Win)
Documented token formulas for visually inspecting a **60-second `1280×720` video**:
- **Naive 1 fps individual frames on Claude** (`(W × H) / 750`): `60 × 1,228.8 = 73,728 tokens` (burns >1/3 of a 200k window!).
- **Native video + audio on Google Gemini / Antigravity** (`~263 video + 32 audio tok/s`): `60 × 295 = 17,700 tokens` (**76% reduction** — makes Antigravity/Gemini ideal for raw-footage triage and audio-visual logging!).
- **Full-coverage `3×2` contact sheets on Claude** (`10 sheets × 6 frames`): `12,288 tokens` (**83.3% reduction**).
- **Targeted `3×2` boundary contact sheet (`1280×720`, 6 key frames):**
  - On **Claude:** **`1,229 tokens`** (**98.3% reduction**).
  - On **Gemini / Antigravity** (`ceil(1280/768) × ceil(720/768) × 258`): **`516 tokens`** (**99.3% reduction**, or `258 tokens` at `<=384×384`).

---

## 11. Production Lessons Learned (Real-World Guardrails & Fixes)

Battle-tested engineering fixes proven during real 4K iPhone `.MOV` Reels production in this workspace:
1. **iPhone 10-Bit HLG HDR Washout:** iPhone `.MOV` files (`hevc Main 10`, `yuv420p10le`, `bt2020nc`, `arib-std-b67`, 2 audio streams: stereo AAC + 4ch spatial) look grey/flat if decoded directly to `yuv420p`. Always map `-map 0:v:0 -map 0:a:0` and tonemap via `zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`.
2. **Never Guess 16:9→9:16 Horizontal Crops (`cx`):** Naive `cx=0.5` misses off-center subjects (brass matka, high pour, shopfronts). Run `contact_sheet.py --grid` (10% yellow vertical gridlines) on source frames to dial exact animated pans `cx0 -> cx1`.
3. **Always Audit Raw Clip Audio Before Keeping Ambience:** Casual background chatter can hide coarse local slang (caught in `IMG_5530.MOV` at 0:05!). Mute ambient audio on risky shots completely.
4. **HyperFrames StaticGuard & GSAP Lint Traps:**
   - Inline `@font-face` CSS directly inside `<style>` in `index.html` (StaticGuard ignores `<link rel="stylesheet">`).
   - Never combine CSS `transform: translateX(-50%)` with a GSAP `y` tween (`gsap_css_transform_conflict`) — use `left:0; right:0; display:flex; justify-content:center` wrapper instead.
   - Never tween `letterSpacing` (lint error); pass `immediateRender: false` on hidden `fromTo` tweens; nudge cut-aligned `tl.set` to `frame / 30 - 0.002`.
5. **Local `ffmpeg`/`ffprobe` Without `sudo` or Homebrew:** If `/opt/homebrew` is non-writable, install `ffmpeg-static` + `@ffprobe-installer/ffprobe` in an isolated `work/tools/` directory (separate from HyperFrames' `package.json`) and symlink binaries into `work/bin/`.
6. **Viral Reels Typography & Free Conversational Voice APIs:**
   - **Zero AI Boxes:** Never use bulky rounded dark cards, gold borders, top pills, or blur fades on viral Reels/Shorts. Default to **2–3 word rhythmic pop subtitles** (`Noto Sans Devanagari 800`, `paint-order: stroke fill` crisp dark outline + shadow + `#FFE066` keyword pop, `0.13s` `back.out(2.2)` snap) so footage breathes edge-to-edge.
   - **Natural Voice:** Prefer free-tier conversational APIs (`tts_vo.py --engine gemini-tts` via free AI Studio `GEMINI_API_KEY` — Gemini Live engine, `Enceladus`/`Charon`; `--engine sarvam` free credits; `--engine elevenlabs` 10k free chars/mo) over read-aloud TTS (`svara-hf`/`gTTS`). Always audition VO & mix via `read_file` before render.
7. **`ebur128` Regex Pitfall:** `ffmpeg -af ebur128` prints `I: -70.0 LUFS` on progress frame 0 before printing the final `Summary:` integrated LUFS at the end. Always parse `re.findall(...)[-1]`, never `re.search(...)`!

---

## 12. Validation, Distribution & Continuous Learning Toolchain

| Tool / Workflow | Command / Mechanism | Purpose & Caveats |
|---|---|---|
| **AAIF Reference Validator (`skills-ref`)** | `skills-ref validate ./reel-director` (or `agentskills` in PyPI 0.1.1 due to Issue #355) | Validates strict 6-field frontmatter, kebab-case naming, and folder-name match. |
| **Agent Skills Validator (Go)** | `agent-skills-validator validate ./skills/*/ --strict` (`coolapso/agent-skills-validator`) | Strict CI gate tracking AAIF spec snapshots. |
| **Claude Code Validator** | `claude plugin validate .claude/skills` | Checks YAML validity for Claude Code (caveat: does not warn on non-AAIF fields that break `claude.ai`/API uploads). |
| **Skillsaw Linter & Porter** | `skillsaw lint` / `skillsaw port --to agent-plugin .` (`skillsaw.org`) | Lints multi-agent skill repos and ports plugins to vendor-neutral Agent Plugins v1. |
| **Vercel Skills CLI (`skills.sh`)** | `npx skills add <owner/repo> --skill <name>` (`vercel-labs/skills`) | Cross-agent installer writing `skills-lock.json` across Claude Code, Antigravity, Codex, Cursor. Always audit & pin commits. |
| **Anthropic `skill-creator`** | `evals/evals.json` + `run_loop.py` (20 positive/near-miss queries, 60/40 train/test split) | Parallel with-skill vs. baseline subagent benchmarking + trigger optimization targeting `>=90%` accuracy. |
| **Google Antigravity Native Loops** | `/agy-customizations` & `/learn` | Live session reflection capturing real editing corrections into Rules vs. Skill updates via human-gated `learning_proposal.md`. |
