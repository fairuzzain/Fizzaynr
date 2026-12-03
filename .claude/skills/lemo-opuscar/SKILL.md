---
name: lemo-opuscar
description: Direct and produce a short film made entirely in code in one of the Lemo-Opuscar library styles (impasto oil, watercolor, ukiyo-e, satellite briefing, exploded teardown and more). Use when the user names /lemo-opuscar, Lemo Opuscar, or asks for a code-made film in one of its named styles. Points to the vendored skill.
---

# Lemo-Opuscar (vendored)

Read `${LEMO_OPUSCAR_SKILL:-<repo root>/vendor/lemo-opuscar/plugin/skills/lemo-opuscar/SKILL.md}` in full and follow it,
passing on the user's arguments. "<skill base directory>" in that file means
`<repo root>/vendor/lemo-opuscar/plugin/skills/lemo-opuscar`. Run its `setup.sh` with
`LEMO_OPUSCAR_HOME=<repo root>/vendor/lemo-opuscar` so it uses the vendored library instead of `~/lemo-opuscar`.

Images still follow this repo's CLAUDE.md defaults (codex-image first). If the vendor folder is missing,
say so in one line: run `bash tools/install_repos.sh`.
