"""Gives a built copy of the game its own name, so it is not mistaken for the live game.

Usage: python3 label.py path/to/dist
"""
import json
import sys
from pathlib import Path

NAME = 'Fourbeat Claude'
root = Path(sys.argv[1])

manifest = root / 'manifest.webmanifest'
data = json.loads(manifest.read_text())
data['name'] = data['short_name'] = NAME
manifest.write_text(json.dumps(data, indent=2))

page = root / 'index.html'
html = page.read_text()
for old, new in (
    ('<title>Fourbeat</title>', f'<title>{NAME}</title>\n    <meta name="robots" content="noindex" />'),
    ('name="apple-mobile-web-app-title" content="Fourbeat"', f'name="apple-mobile-web-app-title" content="{NAME}"'),
    ('property="og:title" content="Fourbeat"', f'property="og:title" content="{NAME}"'),
):
    if html.count(old) != 1:
        sys.exit(f'index.html changed: expected exactly one {old}')
    html = html.replace(old, new)
page.write_text(html)
