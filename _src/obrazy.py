# Przekodowanie prac do WebP (bez metadanych), rozmiar natywny + miniatura.
import json, os, sys
from PIL import Image
SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat = json.load(open(os.path.join(ROOT, '_src', 'cat.json'), encoding='utf8'))
out = {}
os.makedirs(os.path.join(ROOT, 'img', 'p'), exist_ok=True)
for k, v in cat.items():
    for u, t in v['items']:
        fn = u.rsplit('/', 1)[1]
        p = os.path.join(SRC, k + '__' + fn)
        im = Image.open(p); im.load()
        if im.mode not in ('RGB', 'L'): im = im.convert('RGB')
        base = (k + '-' + os.path.splitext(fn)[0]).replace('_', '-').lower()
        w, h = im.size
        im.save(os.path.join(ROOT, 'img', 'p', base + '.webp'), 'WEBP', quality=84, method=6)
        th = min(h, 480); tw = round(w * th / h)
        if th < h:
            im.resize((tw, th), Image.LANCZOS).save(os.path.join(ROOT, 'img', 'p', base + '-m.webp'), 'WEBP', quality=80, method=6)
        out.setdefault(k, []).append({'f': base, 'w': w, 'h': h, 'tw': tw, 'th': th, 't': t})
# autoportret do pierwszego ekranu
a = Image.open(os.path.join(SRC, 'malarstwo_notatnik-osobisty__autoportret.jpg')).convert('RGB')
for W in (2252, 1600, 1100, 760):
    a.resize((W, round(696 * W / 2252)), Image.LANCZOS).save(os.path.join(ROOT, 'img', f'autoportret-{W}.webp'), 'WEBP', quality=86, method=6)
json.dump(out, open(os.path.join(ROOT, '_src', 'prace.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(sum(len(x) for x in out.values()))
