"""Render the code-drawn scenes to /tmp/w/<scene>.mp4 (mkdir -p /tmp/w): python3 tools/scenes/render.py [scene ...]
alert, check, gchat, lure and proof (rule 28) read their facts from /tmp/w/data.json, see tools/flows/test.md"""
import json,os,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
HEIST='vault stumps raid evidence web rickshaw offer'.split()
OFF='hold tiles shield spin scamcall asks hangup dial'.split()
GUN='block standoff gun silent sos film viral number cctv seized arrest'.split()
OVER='face face2 bat balls b0 b02 b1 b2 b3 b4 b5 b6 b7 b8 b9'.split()
BALC='duo solo chant window jacket beckon doorway laugh dates chant2 window2 jacket2 beckon2 doorway2 laugh2'.split()
DINNER='cloche notender limit urgent stages scales cloche2 notender2 limit2 urgent2 stages2'.split()
LEO='lwall lwall2 lclock lmap lvisits lcount ltips'.split()
TUN='dig tshop months lockers plain nochecks dismissed payout empty key dig2 tshop2 months2 lockers2 plain2 payout2 empty2 key2'.split()
ALARM=[k+v for k in 'fclock fbell fpeep falarm fforce fclimb ffilm fcaught fpolice flock fguard'.split() for v in ('','2')]
FILMOFF='oplayer otabs oviews odown oclaim oback'.split()
BTAXI=[k+v for k in 'xride xstamp xcase xid xplug xbook'.split() for v in ('','2')]
APOL='npaper npaper2 ntrim ncert nver'.split()
SLANG='hook codes chat team cute kit'.split()
SRA='xdesk xorder xblank xdates'.split()
TIDE='out steps old moon back walker'.split()
FMT='alert check gchat lure proof'.split()
DATA='/tmp/w/data.json'
D=dict(deal=3.4,stack=3.6,door=2.8,trap=3,office=2.6,call=3,deal2=3.4,stack2=3.6,door2=2.8,trap2=3,office2=2.6,call2=3,strip=3.2,clock=3.8,notice=3.2,swarm=3,swarm2=3,queue=3,queue2=3,**{k+v:2.6 for k in HEIST for v in ('','2')},**{k+v:2.6 for k in OFF for v in ('','2')},**{k:2.6 for k in OVER},**{k+v:3 for k in TIDE for v in ('','2')},**{k+v:2.6 for k in GUN for v in ('','2')},**dict.fromkeys(BALC+DINNER+LEO+TUN+ALARM+FILMOFF+BTAXI+APOL,2.6),**dict.fromkeys(SRA,4),**dict.fromkeys(SLANG,5),**dict.fromkeys(FMT,24))
PAGE=dict(strip='film-cut',clock='film-cut',notice='film-cut',**dict.fromkeys(['swarm','swarm2','queue','queue2'],'helipad'),**{k+v:'bank-heist' for k in HEIST for v in ('','2')},**{k+v:'bank-offline' for k in OFF for v in ('','2')},**dict.fromkeys(OVER,'cricket-over'),**{k+v:'low-tide' for k in TIDE for v in ('','2')},**{k+v:'highway-gun' for k in GUN for v in ('','2')},**dict.fromkeys(BALC,'balcony'),**dict.fromkeys(DINNER,'mayors-dinner'),**dict.fromkeys(LEO,'leopard'),**dict.fromkeys(TUN,'tunnel-heist'),**dict.fromkeys(ALARM,'false-alarm'),**dict.fromkeys(FILMOFF,'film-offline'),**dict.fromkeys(BTAXI,'bike-taxi'),**dict.fromkeys(SLANG,'slang'),**dict.fromkeys(APOL,'film-apology'),**dict.fromkeys(SRA,'sra-order'),**dict.fromkeys(FMT,'formats'))
def f(n):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920));g.goto(f'file:///home/claude/mybombay/tools/scenes/{PAGE.get(n,"bribe-trap")}.html')
        if n in FMT:g.evaluate(f'DATA={json.dumps(json.load(open(DATA)))}')
        x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-r','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'/tmp/w/{n}.mp4'],stdin=subprocess.PIPE)
        for i in range(int(D[n]*30)):
            g.evaluate(f'go("{n}",{i/30})');x.stdin.write(g.screenshot(type='jpeg',quality=94))
        x.stdin.close();x.wait();b.close()
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:list(e.map(f,sys.argv[1:] or [n for n in D if n not in FMT or os.path.exists(DATA)]))
