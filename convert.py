#!/usr/bin/env python3
"""Pobiera XML hurtowni fortrade i zamienia go na CSV dla BaseLinkera.

Uzycie:  python convert.py <URL-lub-sciezka-XML> <katalog-wyjsciowy>
Tworzy:  produkty.csv (pelny import)  i  stany.csv (tylko SKU, stan, cena)
"""
import sys, csv, os, collections, urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import quote

MIN_ITEMS = 100  # zabezpieczenie: pusty/uszkodzony feed nie zeruje stanow w BL

src, out = sys.argv[1], sys.argv[2]
if src.startswith('http'):
    req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
    data = urllib.request.urlopen(req, timeout=120).read()
else:
    data = open(src, 'rb').read()
items = ET.fromstring(data).findall('item')
if len(items) < MIN_ITEMS:
    sys.exit(f'Za malo produktow w feedzie ({len(items)}), przerywam.')

t = lambda i, k: (i.findtext(k) or '').strip()
cnt = collections.Counter(t(i, 'prod_symbol') for i in items)
def sku(i):
    s = t(i, 'prod_symbol')
    if s and cnt[s] == 1:
        return s
    return (s + '-' if s else 'FT') + t(i, 'prod_id')
stock = lambda i: int(float(t(i, 'prod_amount') or 0))

os.makedirs(out, exist_ok=True)
N = max(len(i.find('prod_img')) for i in items)
hdr = ['Numer fortrade', 'SKU', 'EAN', 'Nazwa', 'Cena brutto', 'VAT', 'Stan', 'Waga',
       'Kategoria', 'Producent', 'Opis', 'Link'] + [f'Zdjecie {n}' for n in range(1, N + 1)]
with open(f'{out}/produkty.csv', 'w', newline='', encoding='utf-8') as f, \
     open(f'{out}/stany.csv', 'w', newline='', encoding='utf-8') as g:
    w = csv.writer(f, delimiter=';'); w.writerow(hdr)
    s = csv.writer(g, delimiter=';'); s.writerow(['SKU', 'Stan', 'Cena brutto'])
    for i in items:
        imgs = [quote((x.text or '').strip(), safe=':/?&=%') for x in i.find('prod_img')]
        imgs += [''] * (N - len(imgs))
        w.writerow([t(i, 'prod_id'), sku(i), t(i, 'prod_ean'), t(i, 'prod_name'), t(i, 'prod_price'),
                    t(i, 'taxpercent'), stock(i), t(i, 'prod_weight'), t(i, 'cat_path'),
                    t(i, 'prd_name'), (i.findtext('prod_desc') or '').strip(), t(i, 'prod_link')] + imgs)
        s.writerow([sku(i), stock(i), t(i, 'prod_price')])
print(f'OK: {len(items)} produktow')
