"""Builds the static IFM site. Run: python3 build/build.py  (from the site folder)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pages_c import PAGES
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name, fn in PAGES.items():
    with open(os.path.join(root, name), 'w', encoding='utf-8') as f:
        f.write(fn())
    print('built', name)
