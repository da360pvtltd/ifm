"""Builds the static IFM site. Run: python3 build/build.py  (from the site folder)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pages_c import PAGES
import seo
import videos
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re
src = open(os.path.join(os.path.dirname(__file__),'fx.src.css'),encoding='utf-8').read()
css = re.sub(r'\[\[(-?[\d.]+)\]\]', lambda m: f'calc({m.group(1)} * var(--u))', src)
open(os.path.join(root,'assets/css/fx.css'),'w',encoding='utf-8').write(css)
print('built assets/css/fx.css')
for name, fn in PAGES.items():
    with open(os.path.join(root, name), 'w', encoding='utf-8') as f:
        f.write(fn())
    print('built', name)
videos.write_library(root)
seo.write_files(root, PAGES)
