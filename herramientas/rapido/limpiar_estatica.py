import cv2,sys,numpy as np,subprocess,os
D=sys.argv.pop(1).rstrip('/')+'/'   # carpeta archivo/ del video
def met(a):
    g=cv2.cvtColor(cv2.resize(a,(480,328),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
    # por bandas: la estática suele ocupar solo una franja
    v=np.abs(g[1:]-g[:-1])[:, :].mean(1); return np.array([b.mean() for b in np.array_split(v,8)])
for n in sys.argv[1:]:
    c=cv2.VideoCapture(D+n+'.mp4'); M=[]
    while True:
        ok,a=c.read()
        if not ok: break
        M.append(met(a))
    M=np.array(M); N=len(M); bad=np.zeros(N,bool)
    for i in range(N):
        ref=np.median(M[max(0,i-20):i+21],0); bad[i]=np.any(M[i]>1.8*ref+5)
    b2=bad.copy()
    for i in np.nonzero(bad)[0]: b2[max(0,i-1):i+2]=True
    # tramos largos (>1 s) no son un golpe: se dejan
    runs=[];i=0
    while i<N:
        if b2[i]:
            j=i
            while j<N and b2[j]: j+=1
            runs.append((i,j)); 
            if j-i>30: b2[i:j]=False
            i=j
        else: i+=1
    print(n,N,'golpes',[(round(a/30,1),b-a) for a,b in runs],flush=True)
    c=cv2.VideoCapture(D+n+'.mp4'); w,h=int(c.get(3)),int(c.get(4)); t=f'/tmp/{n}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-','-i',D+n+'.mp4','-map','0:v','-map','1:a?','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',t],stdin=subprocess.PIPE)
    u=None
    for i in range(N):
        ok,a=c.read()
        if not b2[i] or u is None: u=a
        p.stdin.write(u.tobytes())
    p.stdin.close();p.wait(); os.replace(t,D+n+'.mp4')
