# Karykatury od autora (03.12): WebP bez metadanych, orientacja z EXIF, kilka szerokości, bez powiększania.
import json, os, sys, unicodedata
from PIL import Image, ImageOps
SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KOLEJNOSC = ['1.JPG', 'cymes.jpg', 'Michaś.jpg', 'myśliwy.JPG', 'narciarz.jpg', 'P1620756.JPG', 'P1620759.JPG',
             'P1620761.JPG', 'P1660396.JPG', 'P1660402.JPG', 'P1720292kadr.jpg', 'P1730110.JPG', 'P1770585.JPG',
             'P1770587.JPG', 'P1970908.JPG', 'P1980338.JPG', 'P2020638.JPG', 'P2020670.JPG', 'P2080697.JPG',
             'P2170383.JPG', 'P2170640.JPG', 'para.jpg']
TYTULY = {'cymes': 'Cymes', 'michaś': 'Michaś', 'myśliwy': 'Myśliwy', 'narciarz': 'Narciarz', 'para': 'Para'}
MAX = 2400  # dłuższy bok pełnego podglądu
lista = []
for fn in KOLEJNOSC:
    nazwa = unicodedata.normalize('NFC', os.path.splitext(fn)[0])
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, fn)))
    im = im.convert('RGB')
    if max(im.size) > MAX:
        s = MAX / max(im.size)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    w, h = im.size
    slug = unicodedata.normalize('NFKD', nazwa.lower()).encode('ascii', 'ignore').decode().replace(' ', '-')
    base = 'rysunek-karykatury-' + slug
    d = os.path.join(ROOT, 'img', 'p')
    im.save(os.path.join(d, base + '.webp'), 'WEBP', quality=84, method=6)
    th = min(h, 480); tw = round(w * th / h)
    if th < h:
        im.resize((tw, th), Image.LANCZOS).save(os.path.join(d, base + '-m.webp'), 'WEBP', quality=80, method=6)
    sz = []
    for W in (800, 1400):
        if tw < W < w:
            im.resize((W, round(h * W / w)), Image.LANCZOS).save(os.path.join(d, f'{base}-{W}.webp'), 'WEBP', quality=82, method=6)
            sz.append(W)
    lista.append({'f': base, 'w': w, 'h': h, 'tw': tw, 'th': th, 'sz': sz, 't': TYTULY.get(nazwa.lower(), '')})
p = os.path.join(ROOT, '_src', 'prace.json')
P = json.load(open(p, encoding='utf8'))
P['rysunek_humor'] = lista
json.dump(P, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(len(lista))
