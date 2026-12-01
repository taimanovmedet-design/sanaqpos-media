# usage: python3 make.py  -> renders covers/posts with headless chrome
import subprocess,sys
CH='/opt/ms-playwright/chrome-headless-shell-158.0.8127.88/chrome-headless-shell-linux64/chrome-headless-shell'
T='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:{H}px;overflow:hidden;font-family:'Inter',sans-serif;background:linear-gradient(180deg,#0b1f10,#123a1c)}}
.bg{{position:absolute;left:0;right:0;top:{BGT}px;height:1920px;background:url({FR}) {BX}px top/{BS}px auto no-repeat;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 160px)}}
.logo{{position:absolute;top:{LT}px;left:50%;transform:translateX(-50%);background:#fff;border-radius:28px;padding:14px 26px}}
.logo img{{height:96px;display:block}}
.h{{position:absolute;top:{HT}px;left:0;right:0;text-align:center;color:#fff;font-weight:900;font-size:{FS}px;line-height:1.02;letter-spacing:-1px}}
.h span{{color:#3fe05a}}
.phone{{position:absolute;top:{PT}px;right:50px;width:380px;border-radius:54px;background:#111;padding:16px;box-shadow:0 30px 70px rgba(0,0,0,.5);transform:rotate(4deg)}}
.phone img{{width:100%;border-radius:40px;display:block}}
.tag{{position:absolute;top:{TT}px;left:60px;background:#01a628;color:#fff;font-weight:800;font-size:42px;padding:16px 32px;border-radius:999px}}
</style></head><body><div class="bg"></div><div class="logo"><img src="logo_full.png"></div>
<div class="h">{L1}<br><span>{L2}</span></div><div class="phone"><img src="{PH}"></div><div class="tag">{TAG}</div></body></html>'''
items={
 'cover_online':dict(BS=1250,H=1920,BGT=640,FR='fr_online.jpg',BX=-170,LT=250,HT=400,FS=92,PT=1170,TT=1580,L1='Онлайн-магазин',L2='за пару минут',PH='c_shop.png',TAG='Без сайта и программиста'),
 'post1':dict(BS=1080,H=1350,BGT=400,FR='fr_green.jpg',BX=-120,LT=70,HT=220,FS=88,PT=640,TT=1215,L1='Где деньги',L2='из кассы?',PH='c_tovary.png',TAG='Каждая продажа — в отчёте'),
 'post2':dict(BS=1080,H=1350,BGT=400,FR='fr_suit.jpg',BX=-120,LT=70,HT=220,FS=80,PT=640,TT=1215,L1='Кассир продаёт —',L2='владелец видит всё',PH='c_home.png',TAG='Сотрудники и права доступа'),
}
for k,v in items.items():
    open(k+'.html','w').write(T.format(**v))
    subprocess.run([CH,'--no-sandbox','--hide-scrollbars',f"--window-size=1080,{v['H']}",'--virtual-time-budget=5000',f'--screenshot={k}.png','file://'+__import__('os').getcwd()+f'/{k}.html'],stderr=subprocess.DEVNULL)
    from PIL import Image
    im=Image.open(k+'.png').convert('RGB'); im.save(k+'.jpg',quality=92); im.resize((360,int(v['H']/3))).save(k+'_s.jpg')
