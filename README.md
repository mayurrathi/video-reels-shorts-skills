<div align="center">
  <h1>Awesome Video Editing, Reels &amp; YT Shorts Agent Skills</h1>
  <p><b>13 specialized AI agent skills for vertical 9:16 Instagram Reels, YouTube Shorts, TikTok, motion graphics, face-tracked effects, captions, and video QA.</b></p>
</div>

<p align="center">
  <a href="https://github.com/mayurrathi/video-reels-shorts-skills/stargazers"><img src="https://img.shields.io/github/stars/mayurrathi/video-reels-shorts-skills?style=for-the-badge&color=ffd700&logo=github" alt="Stars" /></a>
  <a href="https://github.com/mayurrathi/video-reels-shorts-skills/network/members"><img src="https://img.shields.io/github/forks/mayurrathi/video-reels-shorts-skills?style=for-the-badge&color=0077b5&logo=github" alt="Forks" /></a>
  <a href="https://github.com/mayurrathi/awesome-agent-skills"><img src="https://img.shields.io/badge/Part%20of-Awesome%20Agent%20Skills-7c3aed?style=for-the-badge&logo=github" alt="Awesome Agent Skills" /></a>
</p>

> **Companion Repository:** Looking for general engineering, frontend, marketing, AI agent, and DevOps skills? Check out **[`mayurrathi/awesome-agent-skills`](https://github.com/mayurrathi/awesome-agent-skills)** (966+ skills).

---

## ⭐ Flagship Custom Skill: `reel-director`

[`skills/reel-director`](./skills/reel-director/SKILL.md) is the custom-built vertical video editing pipeline created by **Mayur Rathi**. It edits, reframes, scores, voices, captions, and verifies vertical 9:16 Instagram Reels, YouTube Shorts, and TikTok videos from local `.mp4`/`.mov` assets using typed FFmpeg scripts, HyperFrames GSAP graphics, HDR-to-SDR tone mapping, Hindi/Punjabi VO support, and EBU two-tier loudness QA.

---

## 📦 Quick Install

### Option 1: Install a single skill with `npx skills`
```bash
npx skills add mayurrathi/video-reels-shorts-skills --skill reel-director
```

### Option 2: Manual copy into your agent skills folder
Clone this repo and copy any skill folder into your agent's skills directory (e.g., `.agent/skills/`, `~/.claude/skills/`, or `~/.gemini/config/skills/`):

```bash
git clone https://github.com/mayurrathi/video-reels-shorts-skills.git
cp -r video-reels-shorts-skills/skills/reel-director ~/.claude/skills/
```

---

## 🗂️ Skill Directory (13 Skills)

### 🎬 End-to-End Reels, Shorts & TikTok Editors

| Skill | Frontmatter Name | What It Does | Install |
| :--- | :--- | :--- | :--- |
| **[`reel-director`](./skills/reel-director)** ⭐ | `reel-director` | Custom flagship 9:16 Instagram Reels, YouTube Shorts & TikTok editor with typed FFmpeg scripts, HDR-to-SDR, Hindi/Punjabi VO, captions, HyperFrames GSAP graphics, and EBU two-tier QA. | `npx skills add mayurrathi/video-reels-shorts-skills --skill reel-director` |
| **[`video-edit-skill`](./skills/video-edit-skill)** | `video-edit` | End-to-end 9:16 talking-head reel editor: picks the cleanest take, trims dead air, punches in from 4K, behind-head cutouts, 3 designed looks, animated UI inserts, and safe-zone frame checks. | `npx skills add mayurrathi/video-reels-shorts-skills --skill video-edit-skill` |
| **[`ghost-editor`](./skills/ghost-editor)** | `ghost-editor` | Raw talking-head take to vertical 1080×1920 reel with pause trimming, word-timed captions avoiding the face, motion scenes, checked B-roll, and 21 named styles. | `npx skills add mayurrathi/video-reels-shorts-skills --skill ghost-editor` |
| **[`claude-shorts`](./skills/claude-shorts)** | `shorts` | Interactive longform-to-shortform clip extractor: `faster-whisper` transcription, scored candidate segments, Remotion animated captions, and FFmpeg exports for Shorts/TikTok/Reels. | `npx skills add mayurrathi/video-reels-shorts-skills --skill claude-shorts` |

---

### ✨ Motion Graphics, Effects & Programmatic Video

| Skill | Frontmatter Name | What It Does | Install |
| :--- | :--- | :--- | :--- |
| **[`claude-video-effects`](./skills/claude-video-effects)** | `effects` | 56 talking-head video effects (orbit, spotlight, glass widgets, timeline, headline wall, phone fan, match-cut, speed ramp, etc.) with face tracking behind/around the speaker. | `npx skills add mayurrathi/video-reels-shorts-skills --skill claude-video-effects` |
| **[`bang-motion`](./skills/bang-motion)** | `bang-motion` | Cinematic browser-based motion graphics, openers, bumpers, kinetic typography, and explainers (16:9 or 9:16) with HTML + CSS + GSAP (+ Three.js). | `npx skills add mayurrathi/video-reels-shorts-skills --skill bang-motion` |
| **[`hyperframes`](./skills/hyperframes)** | `figma` | Bring Figma designs, tokens, components, and storyboards into HyperFrames GSAP programmatic video compositions as reconstructed motion. | `npx skills add mayurrathi/video-reels-shorts-skills --skill hyperframes` |
| **[`explainroo`](./skills/explainroo)** | `explainroo` | Generates animated explainer and walkthrough videos (MP4) with local voice-over (no API key required) for YouTube, Reels, and TikTok. | `npx skills add mayurrathi/video-reels-shorts-skills --skill explainroo` |
| **[`motion-skills`](./skills/motion-skills)** | `lower-thirds` | Animated lower thirds, name straps, corner bugs, and broadcast overlays rendered as transparent WebM (alpha) or ProRes 4444. | `npx skills add mayurrathi/video-reels-shorts-skills --skill motion-skills` |
| **[`remotion-skills`](./skills/remotion-skills)** | `remotion-docs` | Remotion documentation search and reference workflow for building programmatic React video compositions. | `npx skills add mayurrathi/video-reels-shorts-skills --skill remotion-skills` |

---

### 🎚️ Craft, Pacing & Video QA

| Skill | Frontmatter Name | What It Does | Install |
| :--- | :--- | :--- | :--- |
| **[`agents-video-editing-skills`](./skills/agents-video-editing-skills)** | `video-qa` | Quality-check rendered videos before delivery: probe resolution, fps, codecs, LUFS loudness/clipping, detect black frames & silence, and build contact sheets. | `npx skills add mayurrathi/video-reels-shorts-skills --skill agents-video-editing-skills` |
| **[`video-production`](./skills/video-production)** | `video-production` | Storytelling, pre-production planning, pacing, B-roll direction, color grading, and production craft across social and brand videos. | `npx skills add mayurrathi/video-reels-shorts-skills --skill video-production` |
| **[`vidmoat-video-skills`](./skills/vidmoat-video-skills)** | `pacing` | Cut rhythm and edit joins: shot lengths by format, varied pacing, strong openings, jump/match cuts, and purposeful transitions. | `npx skills add mayurrathi/video-reels-shorts-skills --skill vidmoat-video-skills` |

---

## 📂 Repository Structure

```text
video-reels-shorts-skills/
├── .gitignore
├── README.md
└── skills/
    ├── agents-video-editing-skills/   # video-qa
    ├── bang-motion/
    ├── claude-shorts/
    ├── claude-video-effects/
    ├── explainroo/
    ├── ghost-editor/
    ├── hyperframes/
    ├── motion-skills/
    ├── reel-director/                 # ★ Custom flagship skill
    ├── remotion-skills/
    ├── video-edit-skill/
    ├── video-production/
    └── vidmoat-video-skills/          # pacing
```

---

## 🙏 Attribution & Licenses

This repository aggregates the custom **`reel-director`** skill alongside curated open-source community video skills so they can be discovered and installed from one place. Individual skills retain their original authors, `LICENSE` files, and upstream credits (including Bang Tutorial for `bang-motion`, `@vibha.in.progress` for `claude-video-effects`, `vidmoat` for `pacing`, and HeyGen for `hyperframes`). Always review any skill's `SKILL.md` and `scripts/` before executing local tooling.

---

## 🙋‍♂️ Maintainer

Curated and maintained by **Mayur Rathi**.
- [GitHub](https://github.com/mayurrathi)
- [Portfolio](https://mayur.bhopal.dev)
- [LinkedIn](https://linkedin.com/in/mayurrathi26)
- Main Skills Library: [awesome-agent-skills](https://github.com/mayurrathi/awesome-agent-skills)
