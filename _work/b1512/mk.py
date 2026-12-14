import subprocess, base64, os
CH='/opt/ms-playwright/chrome-headless-shell-158.0.8127.88/chrome-headless-shell-linux64/chrome-headless-shell'
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
LOGO=b64('logo_full.png')
B=[
 dict(n=1,bg='bg1.png',scr='c_home.png',tag='Новость',card=True,
  h='Sanaq POS<br>теперь в <span>App Store</span>',
  s='Скачать — бесплатно',
  b=['Касса, склад, отчёты и онлайн-магазин','Всё в одном приложении на iPhone','Работает на iPhone и iPad'],
  cta='Скачайте в App Store · sanaqpos.kz'),
 dict(n=2,bg='bg2.png',scr='sale.png',tag='Оплата',card=False,
  h='Наличные, QR, карта,<br>в долг — а итог<br>дня <span>в тетради?</span>',
  s='Sanaq POS считает выручку сам',
  b=['Наличные, карта, QR или в долг','Итог дня — одной цифрой','Всё в телефоне, без тетради'],
  cta='Попробовать бесплатно · sanaqpos.kz'),
 dict(n=3,bg='bg3.png',scr='stock.png',tag='Старт',card=False,
  h='Думаете, касса —<br>это <span>сложно и долго?</span>',
  s='Скачали, добавили товар — продаёте',
  b=['Без установки и оборудования','Сканер — камера телефона','Попробовать можно бесплатно'],
  cta='Попробовать бесплатно · sanaqpos.kz'),
]
for d in B:
  lis=''.join(f'<li><i>✓</i>{x}</li>' for x in d['b'])
  ph=('<div class="cd"><img src="%s"></div>' if d['card'] else '<div class="ph"><img src="%s"></div>') % b64(d['scr'])
  html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans','DejaVu Sans',sans-serif}}
.bg{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,10,.93) 0%,rgba(6,16,10,.8) 36%,rgba(6,16,10,.25) 60%,rgba(6,16,10,.35) 78%,rgba(6,16,10,.85) 100%)}}
.logo{{position:absolute;top:52px;left:60px;background:#fff;border-radius:26px;padding:16px 28px}}
.logo img{{height:104px;display:block}}
.tag{{position:absolute;top:90px;right:60px;border:3px solid #4ade63;color:#4ade63;font-weight:800;font-size:30px;padding:12px 28px;border-radius:999px}}
h1{{position:absolute;top:235px;left:60px;right:60px;color:#fff;font-weight:900;font-size:78px;line-height:1.06;letter-spacing:-1.5px}}
h1 span{{color:#4ade63}}
.sol{{position:absolute;top:520px;left:60px;background:#01a628;color:#fff;font-weight:800;font-size:40px;padding:16px 30px;border-radius:18px}}
ul{{position:absolute;top:670px;left:60px;width:640px;list-style:none}}
li{{color:#fff;font-size:37px;font-weight:700;line-height:1.2;display:flex;align-items:center;gap:22px;margin-bottom:30px;background:rgba(0,0,0,.5);padding:18px 22px;border-radius:20px}}
li i{{flex:none;width:52px;height:52px;border-radius:50%;background:#4ade63;color:#06100a;font-style:normal;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center}}
.ph{{position:absolute;top:585px;right:64px;width:268px;border-radius:44px;border:12px solid #111;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.6);transform:rotate(4deg);background:#fff}}
.ph img,.cd img{{width:100%;display:block}}
.cd{{position:absolute;top:650px;right:56px;width:300px;border-radius:30px;border:6px solid #fff;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.6);transform:rotate(4deg);background:#fff}}
.cta{{position:absolute;left:60px;right:60px;bottom:56px;height:116px;background:#4ade63;border-radius:30px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:42px;white-space:nowrap;color:#06100a;box-shadow:0 14px 40px rgba(74,222,99,.35)}}
</style></head><body><img class="bg" src="{d['bg']}"><div class="ov"></div>
<div class="logo"><img src="{LOGO}"></div><div class="tag">{d['tag']}</div>
<h1>{d['h']}</h1><div class="sol">{d['s']}</div><ul>{lis}</ul>{ph}
<div class="cta">{d['cta']}</div></body></html>'''
  open(f"b{d['n']}.html",'w').write(html)
  subprocess.run([CH,'--no-sandbox','--hide-scrollbars','--virtual-time-budget=4000','--window-size=1080,1350',f"--screenshot={os.getcwd()}/banner{d['n']}.png",f"file://{os.getcwd()}/b{d['n']}.html"],capture_output=True)
from PIL import Image
ims=[Image.open(f'banner{i}.png').convert('RGB').resize((432,540)) for i in (1,2,3)]
W=Image.new('RGB',(1310,540),'white')
for i,im in enumerate(ims): W.paste(im,(i*439,0))
W.save('ban.jpg',quality=82)
for i in (1,2,3): Image.open(f'banner{i}.png').convert('RGB').save(f'banner{i}.jpg',quality=92)
