---
name: gg-cinema-mcp
description: Make a video take or picture in GG Cinema Studio (goheadgaucho.com/cinema) straight from Claude Code through the GGCS MCP server - writes the shot in GG order, quotes the exact price, waits for the user's yes, renders, polls and downloads the take. Use when the user asks for a GG Cinema shot/take/picture, "buat shot GG Cinema", "render kat GG Cinema", asks their GG Cinema credit balance, wants their recent takes, or names /gg-cinema-mcp. For a prompt to paste into the studio page by hand (Mini Kagebunshin, Relight, Upscale, lip sync), use the gg-cinema-shot rules below and stop before step 4.
---

# GG Cinema via MCP (GGCS)

Reply in Bahasa Melayu unless the user writes in English. Shot prompts stay in English.

## 0. Setup (once per machine/environment)
- Server: `ggcs`, HTTP, `https://goheadgaucho.com/api/cinema/mcp`, declared in `$ROOT/.mcp.json`
  (no key in the file). Needs a GG Plan key `ggcs_...` sent as `Authorization: Bearer ggcs_...`.
  Make a key at goheadgaucho.com/cinema/mcp/ (shown once, max 2 keys, daily cap 300 credits by default).
- Local machine: `claude mcp add --transport http ggcs https://goheadgaucho.com/api/cinema/mcp --scope user --header "Authorization: Bearer $GGCS_MCP_KEY"`
  with the key from `.env` (`GGCS_MCP_KEY`). Never put the key in chat or commit it.
- Cloud session: save the key as a network secret for host `goheadgaucho.com`; the proxy injects the header.
- MCP servers load at session start. If the `mcp__ggcs__*` tools are missing, say so in one line
  (add the server, restart the session) and stop. A 401 with "Add your GGCS MCP key" = key missing or wrong.

## 1. Tools (8; only two spend credits)
| Tool | Kind | Use |
|---|---|---|
| `get_account` | read | Credits, GG Plan, what this key can still spend today, takes running |
| `list_models` | read | Seedance 2.5 (up to 4K on JIMAT/PREMIUM), MAGI-2, Nano Banana 2.1, GPT Image 2.6 Flare / Sunburst: sizes, lengths, lanes |
| `quote_price` | read | Exact credits for a take now (same price book as the studio page) |
| `generate_video` | spends | One take on JIMAT / STANDARD / PREMIUM; reference pictures by public https link (`@1`, `@2`) |
| `generate_picture` | spends | One picture, 1K-4K, reference pictures by link |
| `get_take` | read | Queued / rendering (progress) / done (24 h download link) / failed (auto refund) |
| `list_takes` | read | Takes from the last 7 days, newest first |
| `cancel_take` | refund | Stop a take before it renders; all credits back |

Read each tool's schema before the first call; use the parameter names it gives, not guesses.
Not available over MCP (studio page only): Mini Kagebunshin, Relight, Upscale, lip sync (GGCS Avatar / Lip Sync).

## 2. Write the shot (core rule)
Order it the way it happens: **who -> what they do -> where (+ time, weather) -> light -> camera.**
One shot per take; a 10 s clip holds at most 2-3 beats. `@1`, `@2` name reference pictures (public https URLs only).
```
[Who / @1], [action, present tense], [where + time + weather]. [Light by name] light. [Camera move] then [camera move]. [Look: palette, film stock, lens, era].
```
Camera moves (studio names): Static, Dolly in, Dolly out, Slow push in, Slow pull out, Pan left/right, Tilt up/down,
Truck left/right, Crane up/down, Pedestal up/down, Arc left/right, Orbit, Drone rise, Aerial pullback, Handheld,
Tracking, Side tracking, Whip pan, Crash zoom, Dolly zoom, Rack focus, POV, Snorricam, Bullet time, Robot arm,
Slider left/right, Helicopter.
Light: Rembrandt, Butterfly, Split, Rim, Silhouette, Practicals, Window, Overhead, Backlit sun, Soft cross.
Palettes: Monsoon Teal, Golden Kampung, Neon Night Market, Bleach Bypass, Pastel Afternoon, Rust & Fog, Jungle Ambush,
Crimson Stage, Cold Steel, Faded Postcard, Desert Highway, Midnight Rain.
Film: genre (Epic, Drama, Noir, Comedy, Horror, Action), era (1920s-2020s, Near future), tempo (Chaotic, Dynamic, Calm, One take).
Camera: 35mm / 16mm / 8mm / 70mm film, Digital cinema, DV camcorder, Large format; lenses Anamorphic, Vintage anamorphic,
Warm vintage, Diffusion filter, 70s cinema prime, Swirl bokeh, Tilt-shift, Macro; 8-85mm; f/1.4, f/4, f/11.
Over MCP these panels are not switches: write the chosen look into the prompt in words.
Match look to story: kampung -> Golden Kampung + Window/Backlit sun; night chase -> Neon Night Market + Rim + Action/Chaotic.

## 3. Lanes
Same model in every lane; the lane picks the queue, not the quality.
- **JIMAT**: cheapest, GG Plan only, slower. 4K here (from 25 credits).
- **STANDARD**: default; cheapest line free right now.
- **PREMIUM**: most reliable; 4K for everyone (from 198 credits).
Defaults: Seedance 2.5, 720p, 10 s, 16:9 (9:16 for Reels/TikTok), STANDARD unless the user says JIMAT/PREMIUM.
4K renders about 4-8 min per 5 s and comes as HEVC.

## 4. Run (price first, always)
1. `get_account` - check credits and today's remaining key cap.
2. `quote_price` with the exact settings. Show the user: shot prompt, model, lane, resolution, ratio, duration, credits, balance.
3. **Wait for an explicit yes.** Never call `generate_*` without it. Pass the agreed price exactly as the schema asks;
   if the server says the price rose, show the new price and ask again.
4. `generate_video` / `generate_picture`. One take runs at a time per account (30/hour, 20 calls/min per key):
   for a shot list, run takes one after another, not in parallel. A retried call returns the same take; never
   re-submit with new parameters to "retry".
5. Poll `get_take` about every 30 s (longer for 4K) until done or failed. Failed = credits refunded automatically; tell the user.
6. Download the link (valid 24 h) to `${RUNS_DIR:-$ROOT/runs}/gg-cinema-mcp/<slug>/` with curl, check it with
   `ffprobe` (or open the picture), and report path + credits spent. The take is also in My generations.
To stop a queued take: `cancel_take` (full refund). Once rendering it cannot be cancelled.

## 5. Rules
No real people made to say or do things without consent, nothing sexual, no hate, no fakes passed off as real
footage, only reference pictures the user has rights to. If an idea breaks these, say so and offer a fictional version.

## 6. Longer pieces
Write a shot list of 10 s takes with the same `@1` character picture and the same palette for continuity, quote the
total, get one yes for the whole list (or per take if the user prefers), then run them in order and join with ffmpeg.
