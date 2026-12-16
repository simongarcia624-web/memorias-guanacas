# Ejecuta el programa REAL (sin modo ensayo) con un Google y un Whisper falsos que además fallan a propósito.
import sys,os,time,random,threading,json,base64,io,runpy,types,re
R=sys.argv[1]; sys.path[:0]=[R+'/herramientas',R]
import numpy as np, requests, google.auth, google.auth.exceptions
random.seed(int(os.environ.get('SEM','5'))); cuenta={}; L=threading.Lock()
class Cred:
    token=None; n=0
    @property
    def valid(s): return s.token is not None and s.n%7!=0
    def refresh(s,_):
        s.n+=1
        if s.n==1: raise google.auth.exceptions.TransportError('corte falso')
        s.token=None; time.sleep(.2); s.token='t'
def defecto(scopes=None): time.sleep(.1); return Cred(),None
google.auth.default=defecto
TXT={}
class Resp:
    def __init__(s,c,j=None): s.status_code=c; s.j=j; s.text='falla falsa'
    def json(s):
        if s.j is None: raise ValueError('no json')
        return s.j
from PIL import Image
def post(url,headers=None,json=None,timeout=None):
    assert headers['Authorization']=='Bearer t'
    with L: k=len(cuenta); cuenta[k]=url; z=random.random()
    time.sleep(.05)
    if z<.06: raise requests.ConnectionError('corte')
    if z<.12: return Resp(429)
    if z<.16: return Resp(503)
    if z<.19: return Resp(401)
    if z<.21: return Resp(200,None)
    if 'texttospeech' in url:
        t=json['input']['text'].replace(' [long pause]',''); assert t and json['input']['prompt'] and json['voice']['name']=='Iapetus'
        n=int(24000*(.5+len(t)*.062)); x=(np.sin(np.arange(n)/24000*1100)*6000).astype(np.int16)
        if random.random()<.5 and 'choca' not in t or t.startswith('Número siete'): pass
        else: x[-9000:]=0
        x[1]=len(TXT)%30000; TXT[len(x)]=t
        return Resp(200,{'audioContent':base64.b64encode(x.tobytes()).decode()})
    if z<.25: return Resp(200,{'candidates':[{'finishReason':'SAFETY'}]})
    b=io.BytesIO(); Image.new('RGB',(2048,1152),(90,random.randrange(160),110)).save(b,'PNG')
    return Resp(200,{'candidates':[{'content':{'parts':[{'text':'ok'},{'inlineData':{'data':base64.b64encode(b.getvalue()).decode()}}]}}]})
requests.post=post
NUM={'diez':'10','cinco':'5','quince':'15','veinticinco':'25','siete':'7','cuatro':'4','dos':'2','cincuenta':'50','setenta':'70','ochenta':'80','nueve':'9'}
class WM:
    def __init__(s,*a,**k): pass
    def transcribe(s,x,initial_prompt=None,**k):
        d=len(x)/16000; t=min(TXT.items(),key=lambda q:abs(q[0]/24000-d))[1]; ws=[]
        for w in t.split():
            q=re.sub(r'\W','',w.lower()); c=NUM.get(q)
            if c and ws and ws[-1].isdigit(): ws[-1]+=c; continue
            ws.append(c if c else w)
        if random.random()<.3: ws.pop(len(ws)//2)
        p=d*.96/len(ws); seg=types.SimpleNamespace(words=[types.SimpleNamespace(word=' '+w,start=i*p,end=(i+.9)*p) for i,w in enumerate(ws)])
        return iter([seg]),None
m=types.ModuleType('faster_whisper'); m.WhisperModel=WM; sys.modules['faster_whisper']=m
import google_imagenes,google_voz
google_imagenes.ESPERA=.02; _s=time.sleep; google_voz.time=types.SimpleNamespace(sleep=lambda s:_s(min(s,.05)))
sys.argv=['hacer_video.py']+sys.argv[2:]
runpy.run_path(R+'/herramientas/hacer_video.py',run_name='__main__')
