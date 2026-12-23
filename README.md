<div align="center">
  <h1>🎬 Video Reels &amp; Shorts Agent Skills</h1>
  <p><b>Turn raw clips into viral Instagram Reels, YouTube Shorts &amp; TikToks with one prompt.</b></p>
  <p>14 consolidated AI agent skills unified behind the <code>video-studio</code> master router—for <b>Claude Code</b>, <b>Antigravity</b>, <b>Cursor</b> &amp; <b>Codex</b>.</p>
</div>

<p align="center">
  <a href="https://github.com/mayurrathi/video-reels-shorts-skills/stargazers"><img src="https://img.shields.io/github/stars/mayurrathi/video-reels-shorts-skills?style=for-the-badge&color=ffd700&logo=github" alt="Stars" /></a>
  <a href="https://github.com/mayurrathi/video-reels-shorts-skills/network/members"><img src="https://img.shields.io/github/forks/mayurrathi/video-reels-shorts-skills?style=for-the-badge&color=0077b5&logo=github" alt="Forks" /></a>
  <img src="https://img.shields.io/badge/Skills-14%20Consolidated-7c3aed?style=for-the-badge" alt="14 Skills" />
  <img src="https://img.shields.io/badge/Works%20With-Claude%20%7C%20Antigravity%20%7C%20Cursor%20%7C%20Codex-10b981?style=for-the-badge" alt="Compatibility" />
</p>

<p align="center">
  <b>If this saves you hours in Premiere or CapCut, drop a ⭐️ so more creators find it!</b>
</p>

---

## ⚡ 1-Line Quick Start

**Install the master router (`video-studio`) with `npx skills`:**
```bash
npx skills add mayurrathi/video-reels-shorts-skills --skill video-studio
```

**Install all 14 skills at once:**
```bash
npx skills add mayurrathi/video-reels-shorts-skills
```

**Or use the cross-agent pack installer (`claude`, `antigravity`, `cursor`, `codex`, `all`):**
```bash
# Starter pack (video-studio + reel-director + video-edit-skill + video-qa)
curl -fsSL https://raw.githubusercontent.com/mayurrathi/video-reels-shorts-skills/main/install.sh | bash -s -- --pack starter --agent claude

# All 14 skills across every agent
curl -fsSL https://raw.githubusercontent.com/mayurrathi/video-reels-shorts-skills/main/install.sh | bash -s -- --pack all --agent all
```

---

## 🧠 How It Works

You don't need to remember 14 skill names. Invoke **`video-studio`**, and it automatically routes your request to the right specialist skill while keeping context lean and enforcing a final EBU loudness & safe-zone QA check.

```mermaid
flowchart LR
    A["Raw Clips / Long Video"] --> B["video-studio (Master Router)"]
    B --> C["Cut & Captions<br/>(reel-director / video-edit / ghost-editor / shorts)"]
    B --> D["56 Effects & Motion<br/>(effects / bang-motion / hyperframes / lower-thirds)"]
    B --> E["Pacing & Story<br/>(pacing / video-production)"]
    C --> F["video-qa<br/>(-14 LUFS, Safe Zone, Contact Sheet)"]
    D --> F
    E --> F
    F --> G["Ready-to-Post 9:16 Video"]
```

---

## 🎯 Which Skill Should I Use? (5-Second Lookup)

| I want to… | Skill | Copy-Paste Prompt |
| :--- | :--- | :--- |
| Edit a full 9:16 Reel/Short (HDR→SDR, VO, captions, GSAP) | **`reel-director`** ⭐ | `"Use reel-director to turn clip.mov into a 9:16 Reel with Hindi VO, kinetic captions, and -14 LUFS audio."` |
| Turn raw talking-head takes into a punchy reel | **`video-edit-skill`** | `"Use video-edit on these raw clips: pick the best takes, cut dead air, add behind-head text inside the Reels safe zone."` |
| Restyle a talking-head video in 21 creator presets | **`ghost-editor`** | `"Use ghost-editor with Kinetic doc style on my talking-head take and add checked B-roll."` |
| Turn a long podcast / YouTube video into viral clips | **`claude-shorts`** | `"Use shorts to extract the 5 most viral 45-second clips from podcast.mp4 with Bold animated captions."` |
| Add face-tracked effects (orbit, fire word, glass UI) | **`claude-video-effects`** | `"Use effects to add a spotlight intro and behind-head headline wall to hook.mp4."` |
| Build a cinematic promo opener or kinetic explainer | **`bang-motion`** | `"Use bang-motion to build a 9:16 kinetic typography opener and export it to MP4."` |
| Convert Figma frames / storyboards into motion video | **`hyperframes`** | `"Use hyperframes to reconstruct this Figma storyboard as smooth GSAP motion."` |
| Make an animated explainer with free local voice-over | **`explainroo`** | `"Use explainroo to make a 60-second animated explainer short about how DNS works."` |
| Create transparent lower-thirds / subscribe overlays | **`motion-skills`** | `"Use lower-thirds to render a transparent WebM name strap for Mayur Rathi."` |
| Fix a slow, boring, or jumpy cut | **`vidmoat-video-skills`** | `"Use pacing to tighten the first 3 seconds and fix jump cuts in draft.mp4."` |
| Probe & QA any video before uploading | **`agents-video-editing-skills`** | `"Run video-qa on final.mp4 and show me loudness, black frames, and a contact sheet."` |

---

## 📦 Curated Preset Packs

Use `--pack <name>` with [`install.sh`](./install.sh) to install only what you need:

| Pack | Skills Included | Best For |
| :--- | :--- | :--- |
| **`starter`** (4) | `video-studio`, `reel-director`, `video-edit-skill`, `agents-video-editing-skills` | Creators who want clean 9:16 Reels + QA fast |
| **`reels`** (5) | `video-studio`, `reel-director`, `video-edit-skill`, `ghost-editor`, `claude-shorts` | Talking-head editors & podcast clippers |
| **`motion`** (7) | `video-studio`, `claude-video-effects`, `bang-motion`, `hyperframes`, `explainroo`, `motion-skills`, `remotion-skills` | Motion designers, VFX, Figma-to-video & explainers |
| **`qa`** (4) | `video-studio`, `agents-video-editing-skills`, `video-production`, `vidmoat-video-skills` | Editors focused on storytelling, pacing & broadcast QA |
| **`all`** (14) | Every skill in this repository | Full AI video studio |

---

## 🗂️ Complete Skill Directory (14 Skills)

### 🧭 Orchestrator
| Skill | What It Does |
| :--- | :--- |
| **[`video-studio`](./skills/video-studio)** | Master router & 4-stage pipeline that picks the right specialist skill(s) and enforces final `video-qa`. |

### 🎬 End-to-End Reels, Shorts & TikTok Editors
| Skill | Frontmatter Name | What It Does |
| :--- | :--- | :--- |
| **[`reel-director`](./skills/reel-director)** ⭐ | `reel-director` | Custom flagship 9:16 Instagram Reels, YouTube Shorts & TikTok editor with typed FFmpeg scripts, HDR-to-SDR, Hindi/Punjabi VO, captions, HyperFrames GSAP graphics & EBU two-tier QA. |
| **[`video-edit-skill`](./skills/video-edit-skill)** | `video-edit` | End-to-end 9:16 talking-head reel editor: cleanest takes, dead-air cuts, 4K punch-ins, behind-head cutouts, 3 designed looks, UI inserts & Reels safe-zone verification. |
| **[`ghost-editor`](./skills/ghost-editor)** | `ghost-editor` | Vertical 1080×1920 reel editor with pause trimming, face-safe word-timed captions, checked B-roll, sound effects & 21 named styles. |
| **[`claude-shorts`](./skills/claude-shorts)** | `shorts` | Longform-to-shortform clip extractor: `faster-whisper` transcription, candidate scoring, Remotion animated captions & platform-optimized FFmpeg exports. |

### ✨ Motion Graphics, Effects & Programmatic Video
| Skill | Frontmatter Name | What It Does |
| :--- | :--- | :--- |
| **[`claude-video-effects`](./skills/claude-video-effects)** | `effects` | 56 talking-head video effects (orbit, spotlight, glass widgets, timeline, headline wall, phone fan, match-cut, speed ramp) with face tracking. |
| **[`bang-motion`](./skills/bang-motion)** | `bang-motion` | Cinematic browser motion graphics, openers, bumpers, kinetic typography & explainers (16:9 / 9:16) with HTML + CSS + GSAP (+ Three.js). |
| **[`hyperframes`](./skills/hyperframes)** | `figma` | Bring Figma designs, tokens, components & storyboards into HyperFrames GSAP video compositions as reconstructed motion. |
| **[`explainroo`](./skills/explainroo)** | `explainroo` | Animated explainer & walkthrough MP4s with local voice-over (no API key needed) for YouTube, Reels & TikTok. |
| **[`motion-skills`](./skills/motion-skills)** | `lower-thirds` | Transparent animated lower thirds, name straps, corner bugs & broadcast overlays rendered to WebM alpha or ProRes 4444. |
| **[`remotion-skills`](./skills/remotion-skills)** | `remotion-docs` | Remotion documentation search & workflow for programmatic React video compositions. |

### 🎚️ Craft, Pacing & Video QA
| Skill | Frontmatter Name | What It Does |
| :--- | :--- | :--- |
| **[`agents-video-editing-skills`](./skills/agents-video-editing-skills)** | `video-qa` | Quality-check rendered videos before delivery: probe resolution/fps/codecs, LUFS loudness & clipping, detect black frames/silence & generate contact sheets. |
| **[`video-production`](./skills/video-production)** | `video-production` | Storytelling, pre-production planning, pacing, B-roll direction, color grading & production craft. |
| **[`vidmoat-video-skills`](./skills/vidmoat-video-skills)** | `pacing` | Cut rhythm & joins: shot lengths by format, varied pacing, strong openings, jump/match cuts & transitions. |

---

## 🤝 Contribute or Request a Style

Want a new caption preset, effect, or editing workflow?
- **[Request a Skill / Effect →](https://github.com/mayurrathi/video-reels-shorts-skills/issues/new?template=skill_request.md)**
- **[Join Discussions →](https://github.com/mayurrathi/video-reels-shorts-skills/discussions)**
- **[Read CONTRIBUTING.md →](./CONTRIBUTING.md)**

---

## 🙏 Attribution & Safety

This repository bundles the custom **`video-studio`** router and **`reel-director`** flagship skill alongside curated open-source community video skills so creators can install everything from one place. Individual skills retain their original authors, `LICENSE` files, and credits (including Bang Tutorial for `bang-motion`, `@vibha.in.progress` for `claude-video-effects`, `vidmoat` for `pacing`, and HeyGen for `hyperframes`). Always inspect any skill's `SKILL.md` and `scripts/` before executing local tooling.

---

## 🙋‍♂️ More from Mayur Rathi

- **51 Ultra-Curated AI Agent Super-Skills (v2.0):** [mayurrathi/awesome-agent-skills](https://github.com/mayurrathi/awesome-agent-skills)
- **X (Twitter):** [@mayur_lyf](https://x.com/mayur_lyf)
- **Threads:** [@techunfiltered](https://www.threads.com/@techunfiltered)
- **GitHub:** [@mayurrathi](https://github.com/mayurrathi)
- **Portfolio:** [mayur.bhopal.dev](https://mayur.bhopal.dev)
