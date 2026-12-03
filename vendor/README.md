# vendor/

Put external kits here (ignored by git). Defaults the skills look for:

| Kit | Default path | Used by | Override |
|---|---|---|---|
| Motion as Code kit (incl. `nexabot/nexabot.ts`, `.env.nexabot`) | `vendor/Motion_as_kit` | travelcut, recap-reel, collage-motion, window-pass-through, codex-image, title-to-motion-video, vox-colored-nexabot | `MOTION_KIT`, `NEXABOT_TS` |
| video-3d kit | `vendor/video-3d-kit` | video-3d, video-3d-toons | `VIDEO3D_KIT` |

Copy them from your PC (`C:\Users\fairus\Documents\Motion_as_kit`, `C:\Users\fairus\.video-3d-kit`)
or set the override variables in `.env` to where they live.

## External repos (`bash tools/install_repos.sh`)

| Repo | Folder | How it is used |
|---|---|---|
| lemomo-ai/lemo-opuscar | `vendor/lemo-opuscar` | `/lemo-opuscar` skill (code-made films) |
| ManimCommunity/manim | `vendor/manim` (source) | `.venv` package: `.venv/bin/manim` |
| patch-gg/pixelfx | `vendor/pixelfx` | `/pixelfx` skill (pixel VFX, sprite sheets) |
| librosa/librosa | `vendor/librosa` (source) | `.venv` package: beat/tempo/onset analysis |
| Vincentwei1021/video-shotcraft | `vendor/video-shotcraft` | `/video-shotcraft` skill (Remotion product promos) |
| ahujasid/mcp-for-blender | `vendor/mcp-for-blender` | MCP server `blender` in `.mcp.json`; install `addon.py` in Blender |
| pmndrs/react-three-rapier | `vendor/react-three-rapier` | Reference/demo; in a project: `npm i @react-three/rapier` |
