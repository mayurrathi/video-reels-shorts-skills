---
name: video-studio
description: >-
  Master router and consolidated studio workflow for vertical 9:16 Instagram Reels,
  YouTube Shorts, TikTok, motion graphics, face-tracked effects, captions, and video QA.
  Automatically routes any video editing request to the best specialist skill in the
  video-reels-shorts-skills suite and enforces a final Video QA check before delivery.
license: MIT
metadata:
  author: mayurrathi
  version: "1.0.0"
  repository: https://github.com/mayurrathi/video-reels-shorts-skills
---

# Video Studio — Consolidated Reels, Shorts & Motion Orchestrator

Use this skill as the single entry point for any video creation, editing, repurposing, motion graphics, or quality-check task. Instead of guessing between 13 specialist skills, follow the routing table and 4-stage studio pipeline below.

## 1. Route the Request to the Right Specialist Skill

| User Goal | Primary Skill | Optional Companion |
| :--- | :--- | :--- |
| Full 9:16 Reel / Short / TikTok from local `.mp4`/`.mov` (reframe, HDR→SDR, Hindi/Punjabi VO, captions, HyperFrames graphics, LUFS) | `reel-director` | `agents-video-editing-skills` (`video-qa`) |
| Raw 9:16 talking-head takes → cleanest take, dead-air cut, 4K punch-ins, behind-head text, Reels safe zone | `video-edit-skill` (`video-edit`) | `vidmoat-video-skills` (`pacing`) |
| Vertical 1080×1920 reel with 21 named visual styles, checked B-roll, word-timed captions | `ghost-editor` | `agents-video-editing-skills` (`video-qa`) |
| Long podcast / YouTube video → multiple viral short clips with `faster-whisper` + Remotion captions | `claude-shorts` (`shorts`) | `vidmoat-video-skills` (`pacing`) |
| Add face-tracked visual effects (orbit, spotlight, glass widgets, phone fan, fire word, speed ramp) | `claude-video-effects` (`effects`) | `video-edit-skill` |
| Cinematic browser motion graphic, promo opener, kinetic typography, or visual explainer (HTML + GSAP + Three.js) | `bang-motion` | `agents-video-editing-skills` (`video-qa`) |
| Turn Figma frames, design tokens, or storyboards into programmatic GSAP motion video | `hyperframes` (`figma`) | `reel-director` |
| Animated explainer / walkthrough MP4 with local voice-over (no API key needed) | `explainroo` | `vidmoat-video-skills` (`pacing`) |
| Transparent animated lower thirds, name straps, corner bugs (WebM alpha / ProRes 4444) | `motion-skills` (`lower-thirds`) | — |
| Build or debug programmatic React video compositions in Remotion | `remotion-skills` (`remotion-docs`) | `agents-video-editing-skills` (`video-qa`) |
| Fix boring, slow, or jumpy edits; tighten cut rhythm, hooks, and B-roll transitions | `vidmoat-video-skills` (`pacing`) | `video-production` |
| Pre-production script, hook structure, storytelling, B-roll plan, or color grade direction | `video-production` | `vidmoat-video-skills` (`pacing`) |
| Audit any rendered video before posting (resolution, fps, LUFS loudness, black frames, silence, contact sheet) | `agents-video-editing-skills` (`video-qa`) | — |

## 2. The 4-Stage Studio Pipeline

Always execute in order unless the user explicitly asks for a single isolated step:

1. **Pre-Production & Story (`video-production` / `pacing`):**
   - Lock the hook (first 1.5–3 seconds), target aspect ratio (`9:16` for Reels/Shorts/TikTok, `16:9` for YouTube), and target runtime before running heavy renders.
2. **Primary Assembly (`reel-director` / `video-edit-skill` / `ghost-editor` / `claude-shorts`):**
   - Inspect source footage with `ffprobe` first (resolution, fps, HDR transfer, audio channels).
   - Cut dead air, select cleanest takes, and keep captions inside the platform safe zone (avoid bottom 20% caption/UI bar and right-side action buttons on 9:16).
3. **Motion, Effects & Overlays (`claude-video-effects` / `bang-motion` / `hyperframes` / `motion-skills` / `explainroo`):**
   - Layer face-tracked effects, kinetic typography, or transparent lower-thirds only where they reinforce a beat—never clutter every second.
4. **Mandatory Final Delivery QA (`agents-video-editing-skills` / `video-qa`):**
   - Never deliver a rendered video without probing it first.
   - Verify: target resolution & fps, H.264/AAC playback compatibility, integrated loudness (`-14 LUFS` target for social, no clipping), zero accidental black frames or dead silence gaps, and a visual contact sheet check.

## 3. Multi-Skill Composition Rules
- Read only the `SKILL.md` of the 1–2 specialist skills needed for the active stage—do not load all 13 skills into context at once.
- When chaining skills (e.g., `claude-shorts` → `claude-video-effects` → `video-qa`), write intermediate outputs to a clean project folder and verify each handoff file exists before starting the next stage.
