#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/mayurrathi/video-reels-shorts-skills.git"
AGENT="claude"
PACK="all"

usage() {
  cat <<'EOF'
Install AI agent skills from mayurrathi/video-reels-shorts-skills.

Usage:
  ./install.sh [--agent claude|antigravity|cursor|codex|all] [--pack starter|reels|motion|qa|all]

Packs:
  starter  video-studio, reel-director, video-edit-skill, agents-video-editing-skills
  reels    video-studio, reel-director, video-edit-skill, ghost-editor, claude-shorts
  motion   video-studio, claude-video-effects, bang-motion, hyperframes, explainroo, motion-skills, remotion-skills
  qa       video-studio, agents-video-editing-skills, video-production, vidmoat-video-skills
  all      All 14 skills (default)

Agents:
  claude       ~/.claude/skills
  antigravity  ~/.gemini/config/skills
  cursor       ~/.cursor/skills
  codex        ~/.codex/skills
  all          All of the above
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent) AGENT="${2:-claude}"; shift 2 ;;
    --pack)  PACK="${2:-all}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 1 ;;
  esac
done

case "$PACK" in
  starter)
    SKILLS=(video-studio reel-director video-edit-skill agents-video-editing-skills)
    ;;
  reels)
    SKILLS=(video-studio reel-director video-edit-skill ghost-editor claude-shorts)
    ;;
  motion)
    SKILLS=(video-studio claude-video-effects bang-motion hyperframes explainroo motion-skills remotion-skills)
    ;;
  qa)
    SKILLS=(video-studio agents-video-editing-skills video-production vidmoat-video-skills)
    ;;
  all)
    SKILLS=(
      video-studio
      reel-director
      video-edit-skill
      ghost-editor
      claude-shorts
      claude-video-effects
      bang-motion
      hyperframes
      explainroo
      motion-skills
      remotion-skills
      agents-video-editing-skills
      video-production
      vidmoat-video-skills
    )
    ;;
  *)
    echo "Unknown pack: $PACK"; usage; exit 1 ;;
esac

case "$AGENT" in
  claude)      TARGETS=("$HOME/.claude/skills") ;;
  antigravity) TARGETS=("$HOME/.gemini/config/skills") ;;
  cursor)      TARGETS=("$HOME/.cursor/skills") ;;
  codex)       TARGETS=("$HOME/.codex/skills") ;;
  all)         TARGETS=("$HOME/.claude/skills" "$HOME/.gemini/config/skills" "$HOME/.cursor/skills" "$HOME/.codex/skills") ;;
  *)           echo "Unknown agent: $AGENT"; usage; exit 1 ;;
esac

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP_DIR=""

if [[ -d "$SCRIPT_DIR/skills/video-studio" ]]; then
  SOURCE_DIR="$SCRIPT_DIR/skills"
else
  TMP_DIR="$(mktemp -d)"
  trap 'rm -rf "$TMP_DIR"' EXIT
  echo "Cloning $REPO_URL..."
  git clone --depth 1 "$REPO_URL" "$TMP_DIR/repo" >/dev/null
  SOURCE_DIR="$TMP_DIR/repo/skills"
fi

for target in "${TARGETS[@]}"; do
  mkdir -p "$target"
  for skill in "${SKILLS[@]}"; do
    if [[ -d "$SOURCE_DIR/$skill" ]]; then
      rm -rf "$target/$skill"
      cp -R "$SOURCE_DIR/$skill" "$target/$skill"
      echo "  ✓ Installed $skill -> $target/$skill"
    fi
  done
done

echo ""
echo "Done! Installed ${#SKILLS[@]} skill(s) (pack: $PACK, agent: $AGENT)."
echo "Try prompting your agent: \"Use video-studio to turn my raw clip into a 9:16 Reel with captions and run video-qa.\""
