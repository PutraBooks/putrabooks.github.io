#!/usr/bin/env python3
"""Build a temporary export zip (data.json + resized covers) for a series repo."""
import glob
import io
import json
import os
import zipfile

from PIL import Image

man = json.load(open('series/manifest.json', encoding='utf-8'))
vols = []
covers = {}
for v in man.get('volumes', []):
    d = v.get('dir') or v.get('id')
    mds = []
    for p in (
        f'03.Production/{d}/metadata.json',
        f'04.Publishing/{d}/metadata.json',
        f'03.Production/{d}/book.json',
        f'04.Publishing/{d}/book.json',
        f'04.Publishing/{d}/final/metadata.json',
        f'03.Production/{d}/final/metadata.json',
    ):
        if os.path.exists(p):
            try:
                mds.append(json.load(open(p, encoding='utf-8')))
            except Exception:
                pass

    def pick(k):
        for m in mds:
            if m.get(k):
                return m[k]
        return ''

    title = pick('title') or v.get('title') or ''
    sub = pick('subtitle') or v.get('subtitle') or ''
    desc = pick('description') or pick('desc') or ''
    cp = None
    for p in (
        f'03.Production/{d}/cover.jpg',
        f'04.Publishing/{d}/cover.jpg',
        f'05.Art/{d}/cover.jpg',
        f'03.Production/{d}/final/cover.jpg',
    ):
        if os.path.exists(p):
            cp = p
            break
    if not cp:
        c = glob.glob(f'*/{d}/cover.jpg')
        cp = c[0] if c else None
    cn = None
    if cp:
        try:
            im = Image.open(cp).convert('RGB').resize((420, 630), Image.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, 'JPEG', quality=82)
            cn = d.lower() + '.jpg'
            covers[cn] = buf.getvalue()
        except Exception as e:
            print('cover fail', d, e)
    vols.append(dict(id=v.get('id'), dir=d, title=title, subtitle=sub,
                     description=desc, cover=cn))

data = dict(series=man.get('series', ''), prefix=man.get('prefix', ''),
            author=man.get('author', ''), volumes=vols)
os.makedirs('_export/covers', exist_ok=True)
json.dump(data, open('_export/data.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
for n, b in covers.items():
    open('_export/covers/' + n, 'wb').write(b)
with zipfile.ZipFile('_export.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    z.write('_export/data.json', 'data.json')
    for n in covers:
        z.write('_export/covers/' + n, 'covers/' + n)
print('vols', len(vols), 'covers', len(covers),
      'with_desc', sum(1 for x in vols if x['description']))
