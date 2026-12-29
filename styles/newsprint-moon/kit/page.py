"""Builds the newspaper pages and the advert as pictures, and writes where the marked words sit. python3 p/page.py"""
import json,sys,os
from playwright.sync_api import sync_playwright
R='/home/user/w/'
FF=''.join(f"@font-face{{font-family:{n};src:url(file://{R}fonts/{f}.ttf);font-weight:100 1000}}" for n,f in dict(DO='domine',FR='frank',NU='nunito',UN='unif',AL='alfa',YE='yellow',LG='league',OS='oldstd').items())
F=[("Bridge Repairs To Start","Work on the Mill Street bridge will begin on the last Monday of the month, the county said. One lane stays open for carts and cars. The footpath will close after dark until the new rail is in place."),
("Choir Seeks Two Tenors","The chapel choir is short of two tenors before the summer concert. Mr. Penrose will hear anyone who can hold a note, on Thursday evening after seven. No experience is needed and tea is provided."),
("Lost Dog Home Again","A brown terrier missing since Sunday walked back into the bakery on Tuesday, wet but well. The owner, Mrs. Tilley, said he had never been so pleased to see a bun."),
("Bus To Run Later","The last bus to Upper Dunmarrow will leave at half past nine, not nine, from the first of the month. The change follows letters from the night shift at the box works."),
("Council Votes On Benches","Six new benches will be placed along the river walk. The vote was seven to two. Mr. Aldous spoke against, saying the old ones were hard but honest."),
("Rainfall For March","The gauge at the school recorded four inches for the month, the wettest March in eleven years. The lower field is closed to ball games until further notice."),
("School Fair Raises $212","The spring fair raised two hundred and twelve dollars for new library shelves. The cake table sold out before noon. A second fair is planned for the autumn."),
("Clock Stopped Again","The town clock stopped at ten past four on Friday and stayed there all weekend. A man is coming from the city with a part."),
("Whist Drive Results","First prize went to Miss Orchard and second to Mr. Bell. The next drive is on the twentieth, and players are asked to bring their own pencils."),
("New Post Box","A post box has been put up on the corner of Weir Lane after two years of asking. It will be emptied twice a day."),
("Paint Sale On Saturday","Damaged tins will be sold at half price from the back door of the paint works. Buyers should bring a box, and be early.")]
def filler(o,n): return ''.join(f'<h3>{F[(o+i)%len(F)][0]}</h3><p>{F[(o+i)%len(F)][1]}</p><hr>' for i in range(n))
m=lambda k,t:f'<span class=k data-k="{k}">{t}</span>'
CSS=FF+"""*{box-sizing:border-box;margin:0}body{background:#fff;color:#000;font:500 45px/54px DO;-webkit-font-smoothing:antialiased}
p{text-align:justify;hyphens:auto;text-indent:1em;font-weight:560}.k{white-space:nowrap}h3{font:800 58px/62px FR;letter-spacing:-.02em;margin:18px 0 14px}hr{border:0;border-top:4px solid #000;width:210px;margin:34px auto}
.c{position:absolute;top:0;width:880px;overflow:hidden}.r{position:absolute;top:0;bottom:0;width:4px;background:#000}"""
A=f"""<html lang=en><meta charset=utf-8><style>{CSS}h1{{font:900 142px/140px FR;letter-spacing:-.045em;margin:26px 0 30px}}.by{{font:800 36px/42px FR;text-indent:0;margin:0 0 20px;text-align:left}}</style><body style="width:2760px;height:7200px;position:relative">
<div class=c style="left:0">{filler(3,22)}</div><div class=r style="left:909px"></div><div class=c style="left:940px;height:7200px">{filler(0,6)}
<h1>Hobcroft’s To {m('h1','Lend Drills')} {m('h2','For Free')}</h1><p class=by>By RUTH ANNERLEY<br>Courier Staff</p>
<p>The tool counter at Hobcroft Hardware will stop charging for {m('d','drills')} on Monday, and nobody on Mill Street can say why.</p>
<p>“{m('fee','There is no fee')},” said Ida Hobcroft, who runs the shop with her brother Len. “{m('card','You sign the card')}, you take the drill, and on Friday you {m('back','bring it back')}.”</p>
<p>Forty tools now hang on one wall, each in front of its own painted shape, so that a gap can be seen from the door.</p>
<p>Until last week a drill cost two dollars a day to rent. Mr. Hobcroft said the shop would miss the money. His sister said it would not.</p>
<p>The offer covers saws, levels and wrenches too. Ladders are still for sale only.</p><hr>{filler(7,9)}</div><div class=r style="left:1849px"></div><div class=c style="left:1880px">{filler(6,22)}</div></body>"""
B=f"""<html lang=en><meta charset=utf-8><style>{CSS}h1{{font:400 208px/186px LG;margin:20px 0 26px;text-transform:none;letter-spacing:-.005em}}.cap{{font:700 36px/44px FR;margin:16px 0 30px;text-indent:0;text-align:left}}p{{font-size:41px;line-height:49px}}</style><body style="width:2760px;height:5200px;position:relative">
<div class=c style="left:0">{filler(8,16)}</div><div class=r style="left:909px"></div><div class=c style="left:940px;height:5200px">{filler(4,3)}
<h1>Lending Wall Is Half Empty</h1><img id=ph src="file://{R}tex/half.png" style="width:880px;height:690px;display:block"><p class=cap>NUMBER 14 of forty. Most of the drills {m('gone','are out by Friday noon')}, the shop says.</p>
<p>The wall of free tools at Hobcroft Hardware is half bare most weekends, eight weeks after the shop stopped charging.</p>
<p>Few people leave with only the tool. {m('screws','They buy the screws')} on the way out, the bit they forgot on the way back, and quite often a tin of paint.</p><p>“{m('twice','They come in twice')},” said Miss Hobcroft. “Once to fetch it and once to return it. We are never empty.”</p><p>The till, she added, has not been this busy since the war.</p><hr>{filler(1,8)}</div><div class=r style="left:1849px"></div><div class=c style="left:1880px">{filler(2,16)}</div></body>"""
star=' '.join(f"{(100+(100 if i%2==0 else 84)*__import__('math').cos(i*3.14159/18)):.1f},{(100+(100 if i%2==0 else 84)*__import__('math').sin(i*3.14159/18)):.1f}" for i in range(36))
AD=f"""<html><meta charset=utf-8><style>{FF}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1500px;background:#EBDDB6;color:#17402F;position:relative;overflow:hidden}}div,svg,img{{position:absolute}}</style><body>
<div style="inset:26px;border:7px solid #17402F"></div>
<div style="left:70px;top:52px;font:400 236px/216px AL;letter-spacing:-.01em;color:#C8391F">Borrow<br>a drill.</div>
<div style="left:26px;right:26px;top:520px;height:560px;background:#17402F"></div>
<svg style="left:90px;top:545px;width:510px;height:510px" viewBox="0 0 200 200"><circle cx=100 cy=100 r=100 fill="#E3A72E"/></svg>
<img src="file://{R}tex/drillcut.png" style="left:110px;top:570px;width:800px">
<svg style="left:800px;top:560px;width:340px;height:340px;transform:rotate(9deg)" viewBox="0 0 200 200"><polygon points="{star}" fill="#C8391F"/></svg>
<div style="left:800px;top:650px;width:340px;text-align:center;font:400 118px/100px YE;color:#FFF3D2;transform:rotate(-8deg)">Free!</div>
<div style="left:70px;top:1112px;white-space:nowrap;font:400 128px/150px YE;color:#17402F">Bring it back Friday.</div>
<div style="left:76px;top:1290px;white-space:nowrap;font:800 45px/56px FR;letter-spacing:-.01em">No charge. No deposit. Just sign the card.<br><span style="color:#C8391F">HOBCROFT HARDWARE</span>, 12 Mill Street</div></body>"""
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); pos={}
        for n,h,w,H,d in(('A',A,2760,7200,2),('B',B,2760,5200,2),('AD',AD,1200,1500,1.5)):
            if len(sys.argv)>1 and n not in sys.argv[1:]: continue
            open(f'p/{n}.html','w').write(h); q=b.new_page(viewport={'width':w,'height':H},device_scale_factor=d); q.goto(f'file://{R}p/{n}.html'); q.evaluate('document.fonts.ready'); q.wait_for_timeout(500)
            q.screenshot(path=f'p/{n}.png'); pos[n]=q.evaluate("Object.fromEntries([...document.querySelectorAll('.k,#ph')].map(e=>{const r=e.getBoundingClientRect();return[e.dataset.k||e.id,[r.x,r.y,r.width,r.height].map(Math.round)]}))")
        b.close()
    old=json.load(open('p/pos.json')) if os.path.exists('p/pos.json') else {}; old.update(pos); json.dump(old,open('p/pos.json','w')); print(json.dumps(pos))
