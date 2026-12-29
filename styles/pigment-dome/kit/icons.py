"""Ink icons and the line-drawn shirt, as white-badge PNGs. python3 icons.py <outdir>"""
import sys
from playwright.sync_api import sync_playwright
I={
'parcels':'<path d="M14 24 50 8l36 16v44L50 88 14 68Z"/><path d="M14 24 50 42l36-18M50 42v46M32 16l36 18v14"/>',
'refunds':'<circle cx="50" cy="50" r="34"/><path d="M62 37c-3-5-8-7-13-7-7 0-12 4-12 10 0 13 26 7 26 20 0 6-6 10-13 10-6 0-11-2-14-8M50 22v56"/>',
'logins':'<circle cx="32" cy="50" r="18"/><path d="M50 50h38M76 50v16M88 50v12"/>',
'sizing':'<path d="M34 14 12 26l8 20 10-4v44h40V42l10 4 8-20-22-12c-4 9-28 9-32 0Z"/>',
'billing':'<path d="M24 10h52v80l-9-7-8 7-9-7-9 7-8-7-9 7Z"/><path d="M36 32h28M36 48h28M36 64h16"/>',
'returns':'<path d="M22 40h42c12 0 20 8 20 19s-8 19-20 19H34"/><path d="M38 22 20 40l18 18"/>'}
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':400,'height':400})
    for k,v in I.items():
        g.set_content(f'<body style="margin:0;background:transparent"><svg width=400 height=400 viewBox="0 0 200 200"><circle cx=100 cy=100 r=94 fill="#fff" stroke="#111" stroke-width=5 /><g transform="translate(45 45) scale(1.1)" fill=none stroke="#111" stroke-width=8 stroke-linejoin=round stroke-linecap=round>{v}</g></svg>')
        g.screenshot(path=f'{sys.argv[1]}/i-{k}.png',omit_background=True)
    b.close()
