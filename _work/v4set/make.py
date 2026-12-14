import base64, subprocess, json, os, glob, sys
CH=(glob.glob('/opt/ms-playwright/chrome-headless-shell-*/chrome-headless-shell-linux64/chrome-headless-shell') or [''])[0]
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
LOGO=b64('logo_full.png')
CSS='''*{margin:0;padding:0;box-sizing:border-box}
html,body{background:transparent}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,'Noto Sans','DejaVu Sans',sans-serif}
.sub{position:absolute;left:50%;transform:translateX(-50%);top:1400px;max-width:920px;width:max-content;background:rgba(15,15,17,.86);color:#fff;font-weight:800;font-size:50px;line-height:1.2;text-align:center;padding:22px 36px;border-radius:22px;border-left:10px solid #01b42a}
.lab{position:absolute;background:#01a628;color:#fff;font-weight:800;font-size:40px;padding:14px 32px;border-radius:28px;max-width:520px;line-height:1.15;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.card{position:absolute;border-radius:34px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45);border:6px solid #fff;background:#fff}
.card img{width:100%;display:block}
.mark{position:absolute;top:150px;left:40px;background:#fff;border-radius:24px;padding:12px 20px;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.mark img{height:84px;display:block}
.end{position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:56px}
.end img{width:720px}
.end .h{font-size:72px;font-weight:900;color:#0f0f11}
.end .u{background:#01a628;color:#fff;font-size:58px;font-weight:900;padding:24px 60px;border-radius:999px}
.end .a{background:#0f0f11;color:#fff;font-size:44px;font-weight:800;padding:20px 50px;border-radius:999px}
.end .a small{display:block;font-size:26px;font-weight:600;opacity:.75;text-align:center}
'''
def render(name, body, transparent=True):
    open(name+'.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
    a=[CH,'--no-sandbox','--hide-scrollbars','--virtual-time-budget=4000','--window-size=1080,1920',f'--screenshot={os.getcwd()}/{name}.png']
    if transparent: a.append('--default-background-color=00000000')
    subprocess.run(a+[f'file://{os.getcwd()}/{name}.html'],capture_output=True)

only=sys.argv[1:]
for v in json.load(open('plan.json')):
    if only and v['id'] not in only: continue
    d=v['id']; os.makedirs(d,exist_ok=True); os.chdir(d)
    side=v.get('side','right'); top=v.get('cardTop',870)
    render('o_mark',f'<div class="mark"><img src="{LOGO}"></div>')
    for i,(s,e,t) in enumerate(v['subs']): render(f'o_s{i}',f'<div class="sub">{t}</div>')
    for i,c in enumerate(v['cards']):
        w=c.get('w',340); rot=3 if side=='right' else -3
        pos=f'{side}:40px'
        lab=f'<div class="lab" style="bottom:{1920-top+18}px;{pos}">{c["lab"]}</div>'
        img=f'<div class="card" style="top:{top}px;{pos};width:{w}px;transform:rotate({rot}deg)"><img src="{b64("../"+c["img"])}"></div>' if c.get('img') else ''
        render(f'o_c{i}',lab+img)
    render('o_end',f'<div class="end"><img src="{LOGO}"><div class="h">Касса без сложностей</div><div class="u">sanaqpos.kz</div><div class="a"><small>Скачайте в</small>App Store</div></div>')
    os.chdir('..')
print('ok')
