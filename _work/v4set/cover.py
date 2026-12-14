import base64, subprocess, os, glob
from PIL import Image
CH=glob.glob('/opt/ms-playwright/chrome-headless-shell-*/chrome-headless-shell-linux64/chrome-headless-shell')[0]
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
LOGO=b64('logo_full.png')
C=[('v1','Lsuit.png','center 25%','ИИ-офис','Отчёт магазина<br><span>каждое утро в WhatsApp</span>'),
   ('v2','Lwhite.png','center top','Ревизия','Ревизия —<br><span>без закрытия магазина</span>'),
   ('v3','Lbeige.png','center 30%','Смена кассира','Кто сколько продал?<br><span>Видно в телефоне</span>')]
for d,ph,pos,tag,head in C:
    html=f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,'Noto Sans','DejaVu Sans',sans-serif}}
span{{color:#4ade63}}</style></head><body>
<img src="{os.getcwd()}/{ph}" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;object-position:{pos}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(4,14,8,.82) 64%,rgba(4,14,8,.96) 100%)"></div>
<div style="position:absolute;top:320px;left:60px;background:#fff;border-radius:24px;padding:12px 20px"><img src="{LOGO}" style="height:96px;display:block"></div>
<div style="position:absolute;left:60px;right:60px;top:1170px">
<div style="display:inline-block;background:#01a628;color:#fff;font-weight:800;font-size:36px;padding:12px 28px;border-radius:999px;margin-bottom:26px">{tag}</div>
<div style="color:#fff;font-weight:900;font-size:82px;line-height:1.06;letter-spacing:-1.5px">{head}</div></div></body></html>'''
    open(f'{d}/cover.html','w').write(html)
    subprocess.run([CH,'--no-sandbox','--hide-scrollbars','--virtual-time-budget=4000','--allow-file-access-from-files','--window-size=1080,1920',f'--screenshot={os.getcwd()}/{d}/cover.png',f'file://{os.getcwd()}/{d}/cover.html'],capture_output=True)
    Image.open(f'{d}/cover.png').convert('RGB').save(f'{d}/cover.jpg',quality=92)
ims=[Image.open(f'v{i}/cover.jpg').resize((360,640)) for i in (1,2,3)]
W=Image.new('RGB',(1100,640),'white')
for k,im in enumerate(ims): W.paste(im,(k*370,0))
W.save('covers.jpg',quality=80)
