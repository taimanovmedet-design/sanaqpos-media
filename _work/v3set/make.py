import base64, subprocess, json, os
CH='/opt/ms-playwright/chrome-headless-shell-158.0.8127.88/chrome-headless-shell-linux64/chrome-headless-shell'
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
LOGO=b64('logo_full.png')
CSS='''*{margin:0;padding:0;box-sizing:border-box}
html,body{background:transparent}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,'Noto Sans','DejaVu Sans',sans-serif}
.sub{position:absolute;left:50%;transform:translateX(-50%);top:1400px;max-width:920px;width:max-content;background:rgba(15,15,17,.86);color:#fff;font-weight:800;font-size:50px;line-height:1.2;text-align:center;padding:22px 36px;border-radius:22px;border-left:10px solid #01b42a}
.lab{position:absolute;top:780px;right:40px;background:#01a628;color:#fff;font-weight:800;font-size:42px;padding:16px 34px;border-radius:999px;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.card{position:absolute;top:870px;right:40px;transform:rotate(3deg);width:340px;border-radius:40px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45);border:8px solid #111;background:#fff}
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
    html=f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
    open(name+'.html','w').write(html)
    args=[CH,'--no-sandbox','--hide-scrollbars','--window-size=1080,1920',f'--screenshot={os.getcwd()}/{name}.png']
    if transparent: args.append('--default-background-color=00000000')
    subprocess.run(args+[f'file://{os.getcwd()}/{name}.html'],capture_output=True)

V=json.load(open('plan.json'))
for v in V:
    d=v['id']; os.makedirs(d,exist_ok=True); os.chdir(d)
    render('o_mark',f'<div class="mark"><img src="{LOGO}"></div>')
    for i,(s,e,t) in enumerate(v['subs']): render(f'o_s{i}',f'<div class="sub">{t}</div>')
    for i,c in enumerate(v['cards']):
        img=f'<div class="card"><img src="{b64("../"+c["img"])}"></div>' if c.get('img') else ''
        render(f'o_c{i}',f'<div class="lab">{c["lab"]}</div>'+img)
    render('o_end',f'<div class="end"><img src="{LOGO}"><div class="h">Касса без сложностей</div><div class="u">sanaqpos.kz</div><div class="a"><small>Скачайте в</small>App Store</div></div>')
    # cover
    ph=b64('../'+v['look'])
    cov=f'''<div style="position:absolute;inset:0;background:url({ph}) center {v.get('pos','top')}/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(4,14,8,.82) 64%,rgba(4,14,8,.96) 100%)"></div>
<div class="mark" style="top:320px;left:60px"><img src="{LOGO}"></div>
<div style="position:absolute;left:60px;right:60px;top:1170px">
<div style="display:inline-block;background:#01a628;color:#fff;font-weight:800;font-size:36px;padding:12px 28px;border-radius:999px;margin-bottom:26px">{v['tag']}</div>
<div style="color:#fff;font-weight:900;font-size:92px;line-height:1.04;letter-spacing:-1.5px">{v['head']}</div></div>'''
    render('cover',cov,False)
    os.chdir('..')
print('ok')
