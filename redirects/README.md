Redirect pages copied into the live site by the deploy workflow (`.github/workflows/deploy.yml`, step "Add redirects for moved pages").

## Short episode links: `blacktome.d20deathmatch.com/ep/<key>`
Used by the 24/7 chat bot (and fine anywhere else) because the real page URLs are long and full of commas and brackets.
- The list is `ep_links.tsv`: key, bot code (from the master file name `D20_<code>_247.mp4`), title, full page URL.
- Keys: main series `s<season>e<episode>` (s1e3); specials use the code without the number (`100_WWP` → `wwp`, `103_Hof25` → `hof25`); side series keep the code (`C040` → `c040`).
- **New episode:** add one line to `ep_links.tsv` (copy the page's address from the live site), run `python3 tools/make_ep_links.py` from the repo root, commit and push. Then put the short link in studio-scripts `d20/247/episodes.tsv` (3rd column) and copy that file to the office PC (`D:\D20_247\config\episodes.tsv`).
- **A page gets renamed:** change its URL in `ep_links.tsv`, run the script, push. The short link stays the same.

## Moved pages: `episodes/...`
Old addresses that still need to work after a page was renamed.
- `episodes/season-6/123---×-wounded-warrior-project,...(title-not-in-metadata)` → the WWP page (renamed 2026-12-09; the old URL is in YouTube descriptions).
