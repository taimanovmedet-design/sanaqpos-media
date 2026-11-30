import json,subprocess,sys
d=json.load(open('subs.json'));segs=d['segs']
ov=[('o_intro.png',0,2.6),('o_mark.png',2.6,10.6),('o_mark.png',32.5,35.3),
    ('o_cC.png',10.6,17.2),('o_cD.png',17.2,22.0),('o_cE.png',22.0,27.6),('o_cF.png',27.6,32.5)]
for i,(a,b,t) in enumerate(segs[:-1]):
    nxt=segs[i+1][0]; ov.append((f'o_s{i}.png',a,min(b+0.3,nxt-0.02)))
ov.append(('o_end.png',35.3,99))
inp=['-i','avatar.mp4']
for f,_,_ in ov: inp+=['-loop','1','-i',f]
fc='[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,split[a][b];[b]boxblur=24:2,eq=brightness=-0.22[bl];[a][bl]overlay=enable=\'between(t,10.6,32.5)\'[v0];'
cur='v0'
for k,(f,s,e) in enumerate(ov):
    fc+=f"[{cur}][{k+1}:v]overlay=0:0:shortest=1:enable='between(t,{s},{e})'[v{k+1}];"
    cur=f'v{k+1}'
fc+=f"[{cur}]tpad=stop_mode=clone:stop_duration=1.5,format=yuv420p[vo];[0:a]apad=pad_dur=1.5[ao]"
cmd=['ffmpeg','-y','-v','error']+inp+['-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','final.mp4']
subprocess.run(cmd,check=True)
