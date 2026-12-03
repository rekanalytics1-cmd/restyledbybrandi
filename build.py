#!/usr/bin/env python3
"""Rebuild the services section and service schema in index.html from services.json."""
import json, re, html
d = json.load(open('services.json'))
url = d['booking_url']
e = html.escape

def li(i):
    desc = f'<span class="desc">{e(i["desc"])}</span>' if i.get('desc') else ''
    dep = f'<span class="dep">{e(i["deposit"])}</span>' if i.get('deposit') else ''
    return (f'<li><div class="row"><span class="nm">{e(i["name"])}</span>'
            f'<span class="dots" aria-hidden="true"></span><span class="pr">{e(i["price"])}</span></div>'
            f'{desc}{dep}</li>')

groups = ''.join(
    f'<div class="menu"><h3>{e(g["name"])}</h3><ul>{"".join(li(i) for i in g["items"])}</ul>'
    f'<a class="more" href="{url}" rel="noopener">Book {e(g["name"].lower())}</a></div>'
    for g in d['groups'])
section = f'<!--SERVICES:START-->\n<div class="menus">{groups}</div>\n<!--SERVICES:END-->'

offers = []
for g in d['groups']:
    for i in g['items']:
        o = {"@type": "Offer", "itemOffered": {"@type": "Service", "name": i['name']}}
        m = re.match(r'\$(\d+)', i['price'])
        if m: o["price"] = m.group(1); o["priceCurrency"] = "USD"
        offers.append(o)
schema = '"makesOffer": ' + json.dumps(offers, indent=2, ensure_ascii=False)

s = open('index.html').read()
s, n1 = re.subn(r'<!--SERVICES:START-->.*?<!--SERVICES:END-->', lambda m: section, s, flags=re.S)
s, n2 = re.subn(r'"makesOffer": \[.*?\n      \](?=\n    \})', lambda m: schema.replace('\n', '\n      '), s, flags=re.S)
assert n1 == 1 and n2 == 1, (n1, n2)
open('index.html', 'w').write(s)
print('rebuilt', sum(len(g['items']) for g in d['groups']), 'services')
