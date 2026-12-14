import json,subprocess,sys
V={v['id']:v for v in json.load(open('../plan.json'))}
v=V[sys.argv[1]]
ov=[('o_mark.png',0,v['end'])]
for i,c in enumerate(v['cards']): ov.append((f'o_c{i}.png',c['s'],c['e']))
S=v['subs']
for i,(a,b,t) in enumerate(S):
    nxt=S[i+1][0] if i+1<len(S) else v['end']
    ov.append((f'o_s{i}.png',a,min(b+0.3,nxt-0.02)))
ov.append(('o_end.png',v['end'],99))
inp=['-i','avatar.mp4']
for f,_,_ in ov: inp+=['-loop','1','-i',f]
fc='[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[v0];'
cur='v0'
for k,(f,s,e) in enumerate(ov):
    fc+=f"[{cur}][{k+1}:v]overlay=0:0:shortest=1:enable='between(t,{s},{e})'[v{k+1}];"; cur=f'v{k+1}'
fc+=f"[{cur}]tpad=stop_mode=clone:stop_duration=1.5,format=yuv420p[vo];[0:a]apad=pad_dur=1.5[ao]"
subprocess.run(['ffmpeg','-y','-v','error']+inp+['-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','final.mp4'],check=True)
