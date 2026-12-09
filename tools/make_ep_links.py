"""Short Black Tome links: https://blacktome.d20deathmatch.com/ep/<key>

The list is redirects/ep_links.tsv (key, bot code, title, full page URL).
The deploy workflow runs this after the Quartz build:
    python3 tools/make_ep_links.py public
It checks that every page in the list exists in the build, then writes public/ep/<key>.html.
If a page is missing (renamed, or a typo in the list) the deploy stops and names the line to fix.
Run without an argument to just check the list against a local build in public/."""
import html, os, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://blacktome.d20deathmatch.com/"
pub = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "public")
write = len(sys.argv) > 1
lines = open(os.path.join(ROOT, "redirects", "ep_links.tsv"), encoding="utf-8").read().splitlines()
rows, problems, keys = [], [], set()
for n, line in enumerate(lines[1:], start=2):
    if not line.strip():
        continue
    f = line.split("\t")
    if len(f) < 4 or not f[3].startswith(SITE):
        problems.append(f"line {n}: needs 4 tab-separated columns ending in a {SITE}... address"); continue
    key, code, title, url = f[:4]
    if key in keys:
        problems.append(f"line {n}: key '{key}' is used twice")
    keys.add(key)
    page = os.path.join(pub, urllib.parse.unquote(url[len(SITE):]) + ".html")
    if not os.path.exists(page):
        problems.append(f"line {n} ({key}): no page at {url}. Was it renamed? Copy the new address from the live site into ep_links.tsv.")
    rows.append((key, title, url))
if problems:
    for p in problems:
        print("::error file=redirects/ep_links.tsv::" + p if os.environ.get("GITHUB_ACTIONS") else "PROBLEM: " + p)
    sys.exit(1)
if write:
    out = os.path.join(pub, "ep"); os.makedirs(out, exist_ok=True)
    for key, title, url in rows:
        t, u = html.escape(title), html.escape(url)
        open(os.path.join(out, key + ".html"), "w", encoding="utf-8").write(
            f'<!DOCTYPE html>\n<html lang="en-us">\n<head>\n<meta charset="utf-8">\n<title>{t} | D20 Deathmatch D&amp;D Wiki</title>\n'
            f'<meta property="og:title" content="{t}">\n<link rel="canonical" href="{u}">\n<meta name="robots" content="noindex">\n'
            f'<meta http-equiv="refresh" content="0; url={u}">\n</head>\n<body><a href="{u}">{t}</a></body>\n</html>\n')
print(f"{len(rows)} short links OK" + (f", written to {out}" if write else ""))
