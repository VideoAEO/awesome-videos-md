"""Rebuild the picture collection and the template counts in README.md.

To add a template: put its 480x270 picture (270x480 for a vertical one) at assets/cards/<id>.jpg, add a line to
assets/cards/cards.json, then run `python3 assets/build_readme.py` in the repo root. Never edit the collection by hand.
Order in cards.json is order on the page: each section shows its first rows, the rest sit behind "Show more".
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://videoaeo.com/awesome-videos-md/'
# id, heading, pictures per row, pictures shown before "Show more"
SECTIONS = [
    ('saas', 'SaaS promos', 3, 6),
    ('speaker', 'Explainers with a speaker', 3, 6),
    ('explainer', 'Explainers without a speaker', 3, 6),
    ('short', 'Social shorts (vertical)', 4, 4),
    ('physical', 'Physical products', 3, 6),
    ('logo', 'Intros and outros', 3, 6),
]


def table(cards, per_row):
    rows = []
    for start in range(0, len(cards), per_row):
        cells = []
        for c in cards[start:start + per_row]:
            alt = html.escape(f"{c['name']} video template: {c['line']}")
            url = f"{SITE}{c['id']}/"
            cells.append(f'<td width="{100 // per_row}%" align="center"><a href="{url}"><img src="assets/cards/{c["id"]}.jpg" alt="{alt}"></a>'
                         f'<br><a href="{url}"><b>{html.escape(c["name"])}</b></a></td>')
        rows.append('<tr>\n' + '\n'.join(cells) + '\n</tr>')
    return '<table>\n' + '\n'.join(rows) + '\n</table>'


def main():
    cards = json.load(open(os.path.join(ROOT, 'assets/cards/cards.json'), encoding='utf-8'))
    ids = [c['id'] for c in cards]
    assert len(ids) == len(set(ids)), 'a template is listed twice in cards.json'
    unknown = {c['section'] for c in cards} - {s[0] for s in SECTIONS}
    assert not unknown, f'unknown sections in cards.json: {unknown}'
    for i in ids:
        assert os.path.exists(os.path.join(ROOT, f'assets/cards/{i}.jpg')), f'no picture for {i}'

    out = []
    for key, title, per_row, shown in SECTIONS:
        group = [c for c in cards if c['section'] == key]
        out.append(f'### {title}\n\n{table(group[:shown], per_row)}')
        rest = group[shown:]
        if rest:
            out.append(f'<details>\n<summary><b>Show {len(rest)} more</b></summary>\n<br>\n\n{table(rest, per_row)}\n\n</details>')

    path = os.path.join(ROOT, 'README.md')
    text = open(path, encoding='utf-8').read()
    text, n = re.subn(r'(<!-- collection:start.*?-->\n).*?(<!-- collection:end -->)',
                      lambda m: m[1] + '\n' + '\n\n'.join(out) + '\n\n' + m[2], text, flags=re.S)
    assert n == 1, 'collection markers missing from README.md'
    text = re.sub(r'templates-\d+-', f'templates-{len(cards)}-', text)
    text = re.sub(r'all \d+ templates', f'all {len(cards)} templates', text)
    open(path, 'w', encoding='utf-8').write(text)
    print(f'{len(cards)} templates')


if __name__ == '__main__':
    main()
