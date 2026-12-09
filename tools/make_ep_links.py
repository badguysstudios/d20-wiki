"""Make the short Black Tome links (/ep/<key>) from redirects/ep_links.tsv.
Run from the repo root:  python3 tools/make_ep_links.py
Each line of ep_links.tsv: key, bot code, title, full page URL. Writes redirects/ep/<key>.html;
the deploy workflow copies redirects/ep into public/, so https://blacktome.d20deathmatch.com/ep/<key> opens the page."""
import html, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, "redirects", "ep_links.tsv")
out = os.path.join(ROOT, "redirects", "ep")
shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
n = 0
for line in open(src, encoding="utf-8").read().splitlines()[1:]:
    if not line.strip(): continue
    key, code, title, url = line.split("\t")[:4]
    t, u = html.escape(title), html.escape(url)
    open(os.path.join(out, key + ".html"), "w", encoding="utf-8").write(
        f'<!DOCTYPE html>\n<html lang="en-us">\n<head>\n<meta charset="utf-8">\n<title>{t} | D20 Deathmatch D&amp;D Wiki</title>\n'
        f'<meta property="og:title" content="{t}">\n<link rel="canonical" href="{u}">\n<meta name="robots" content="noindex">\n'
        f'<meta http-equiv="refresh" content="0; url={u}">\n</head>\n<body><a href="{u}">{t}</a></body>\n</html>\n')
    n += 1
print(n, "short links written to redirects/ep/")
