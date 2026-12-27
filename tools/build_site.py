#!/usr/bin/env python3
"""Collect only the files the card needs into a clean folder, ready to upload.

Usage:
    python tools/build_site.py                  -> builds ./site from this folder
    python tools/build_site.py path/to/card     -> builds path/to/card/site
    python tools/build_site.py --allow-search   -> let search engines list the page

Upload the `site` folder, never the whole project. Notes, prompts and source photos stay at home.
Version 1.0 - 2026-12-27
"""
import argparse, io, os, re, shutil, sys

ap = argparse.ArgumentParser(description='Build the clean upload folder for a hologram card.')
ap.add_argument('project', nargs='?', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ap.add_argument('--out', default='site')
ap.add_argument('--allow-search', action='store_true', help='do not ask search engines to stay away')
a = ap.parse_args()

root = os.path.abspath(a.project)
out = os.path.join(root, a.out)
page_path = os.path.join(root, 'index.html')
if not os.path.isfile(page_path):
    sys.exit('No index.html in ' + root)
page = io.open(page_path, encoding='utf-8', newline='').read()

MARK = '.built-by-build_site'
if os.path.isdir(out) and os.listdir(out) and not os.path.isfile(os.path.join(out, MARK)):
    sys.exit('The folder "%s" exists and this tool did not make it. Choose another --out or empty it yourself.' % out)
if os.path.isdir(out):
    shutil.rmtree(out)
os.makedirs(out)
io.open(os.path.join(out, MARK), 'w').write('made by tools/build_site.py; safe to delete\n')

start, end = page.index('const CARD = {'), page.index('/* ---------- 2. Setup')
card = page[start:end]
names = sorted(set(re.findall(r"'([\w./-]+\.(?:mp4|webm|m4a|mp3|wav|pdf|vcf|jpg|jpeg|png))'", card)))
vcard = (re.search(r"vcard:\s*'([^']+)'", card) or [None, ''])[1]
download_name = (re.search(r"file:\s*'([^']+)'", card) or [None, ''])[1]     # a download name, not a file on disk

if a.allow_search:
    page = re.sub(r'<meta name="robots"[^>]*>\r?\n?', '', page)
io.open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='').write(page)

copied, missing = [('index.html', len(page.encode('utf-8')))], []
for name in names:
    if name == download_name:
        continue
    src = os.path.join(root, name)
    if os.path.isfile(src):
        dst = os.path.join(out, name)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        copied.append((name, os.path.getsize(src)))
    else:
        missing.append(name)

headers = []
if not a.allow_search:
    headers += ['/*', '  X-Robots-Tag: noindex, nofollow']
if vcard:
    headers += ['/' + vcard, '  Content-Type: text/vcard; charset=utf-8']
io.open(os.path.join(out, '_headers'), 'w', newline='\n').write('\n'.join(headers) + '\n')     # read by Netlify and some other hosts
io.open(os.path.join(out, 'robots.txt'), 'w', newline='\n').write('User-agent: *\n' + ('Allow: /\n' if a.allow_search else 'Disallow: /\n'))

print('Built %s' % out)
for name, size in copied:
    note = '   <- heavy for phones, think about a smaller export' if size > 8e6 else ''
    print('  %-28s %6.1f MB%s' % (name, size / 1e6, note))
for name in missing:
    print('  MISSING %s (its button shows a message, or the stand-in figure appears)' % name)
print('Search engines: %s' % ('allowed' if a.allow_search else 'asked to stay away'))
print('Everything in this folder becomes public for anyone with the link. Read the list before you upload.')
