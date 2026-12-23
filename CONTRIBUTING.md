# Contributing to Video Reels & Shorts Agent Skills

Contributions are welcome—whether it's a new editing workflow, caption style, FFmpeg recipe, motion template, or QA check.

## Adding a New Skill

1. Fork the repository and create a branch (`git checkout -b feat/add-my-skill`).
2. Add your skill under `skills/<kebab-case-name>/SKILL.md` with standard YAML frontmatter (`name`, `description`, `license`).
3. Include only clean, auditable text/scripts (no compiled binaries, no `node_modules/`, no large `.mp4`/`.mov` files).
4. Add your skill to:
   - The routing table in `skills/video-studio/SKILL.md`
   - `.claude-plugin/marketplace.json`
   - `install.sh`
   - `README.md`
5. Open a Pull Request describing what the skill does and an example prompt that triggers it.

## Requesting a Skill or Effect

Not sure how to build a skill yet? [Open a Skill Request issue](https://github.com/mayurrathi/video-reels-shorts-skills/issues/new?template=skill_request.md) describing the editing workflow or creator style you want automated.
