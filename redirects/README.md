Redirect pages copied into the live site by the deploy workflow (`.github/workflows/deploy.yml`, step "Add redirects for moved pages").

## Short episode links: `blacktome.d20deathmatch.com/ep/<key>`
Used by the 24/7 chat bot (and fine anywhere else) because the real page URLs are long and Twitch cuts them at commas and brackets.
- The list is `ep_links.tsv`: key, bot code (from the master file name `D20_<code>_247.mp4`), title, full page URL. One line per episode.
- Keys: main series `s<season>e<episode>` (S7E12 → `s7e12`); specials use the code without the number (`100_WWP` → `wwp`, `103_Hof25` → `hof25`); side series keep the code (`C040` → `c040`). Lowercase, unique.
- The deploy builds the `/ep/` pages itself (`tools/make_ep_links.py public`, after the Quartz build). Nothing to generate by hand.
- **The deploy fails if a page in the list doesn't exist** (renamed page, typo). The error names the line. Fix that line and push again; the rest of the wiki waits until then.

### New episode
The list is made in studio-scripts, not edited here: add the episode (with its full page address as `wiki`) to `d20/247/episodes.json`, run `python3 build_lookup.py`, and copy the `ep_links.tsv` it writes over this folder's `ep_links.tsv`. Steps: studio-scripts `d20/247/README.md`, "Adding a new episode to the 24/7". Then push here, check the Actions run is green, and open `https://blacktome.d20deathmatch.com/ep/<key>`.

### A page gets renamed
Put its new address in `wiki` in studio-scripts `d20/247/episodes.json`, run `build_lookup.py`, copy `ep_links.tsv` here (and add an old-address redirect below if the old URL is in YouTube descriptions). The short link and the bot don't change.

### Check locally
`npx quartz build`, then `python3 tools/make_ep_links.py` (checks only, writes nothing).

## Moved pages: `episodes/...`
Old addresses that still need to work after a page was renamed.
- `episodes/season-6/123---×-wounded-warrior-project,...(title-not-in-metadata)` → the WWP page (renamed 2026-12-09; the old URL is in YouTube descriptions).
