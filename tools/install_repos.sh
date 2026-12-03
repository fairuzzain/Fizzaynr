#!/usr/bin/env bash
# Clone/update the 7 external repos into vendor/ and install their dependencies.
# Safe to re-run. Works in Git Bash (Windows), macOS and Linux.
#   bash tools/install_repos.sh
set -u
ROOT=$(git rev-parse --show-toplevel); cd "$ROOT"
set -a; [ -f "$ROOT/.env" ] && . "$ROOT/.env"; set +a
V="${VENDOR_DIR:-$ROOT/vendor}"; mkdir -p "$V"
REPOS="lemomo-ai/lemo-opuscar ManimCommunity/manim patch-gg/pixelfx librosa/librosa
Vincentwei1021/video-shotcraft ahujasid/mcp-for-blender pmndrs/react-three-rapier"
for r in $REPOS; do
  d="$V/${r#*/}"
  if [ -d "$d/.git" ]; then git -C "$d" pull -q --ff-only && echo "updated $r"
  else git clone -q --depth 1 "https://github.com/$r.git" "$d" && echo "cloned  $r"; fi
done

# Python: manim, librosa, Blender MCP server -> repo .venv
# (Linux needs Pango headers for manim: sudo apt-get install libpango1.0-dev pkg-config)
command -v uv >/dev/null || { echo "x uv missing: https://docs.astral.sh/uv/"; exit 1; }
[ -d .venv ] || uv venv -q -p 3.12 .venv
PY=.venv/bin/python; [ -x "$PY" ] || PY=.venv/Scripts/python.exe
uv pip install -q -p "$PY" manim librosa mcp-for-blender && echo "python: manim, librosa, mcp-for-blender ok"

# Node deps
(cd "$V/pixelfx" && npm ci --no-audit --no-fund --loglevel=error) && echo "npm: pixelfx ok"
(cd "$V/video-shotcraft" && npm ci --no-audit --no-fund --loglevel=error) && echo "npm: video-shotcraft ok"
(cd "$V/react-three-rapier" && npx -y yarn@1.22.21 install --frozen-lockfile --silent) && echo "yarn: react-three-rapier ok"
(cd "$V/lemo-opuscar" && LEMO_OPUSCAR_HOME="$V/lemo-opuscar" sh plugin/skills/lemo-opuscar/scripts/setup.sh deps | tail -3)

echo "Blender MCP: also install addon.py from $V/mcp-for-blender into Blender (Edit > Preferences > Add-ons > Install)."
