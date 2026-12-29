# Recortes de fotos y clips quietos (v_*) a partir de archivo/. Uso: recortes.py <carpeta archivo>
import sys,os,subprocess
from PIL import Image
A=sys.argv[1].rstrip('/')+'/'
C={'a67_02c':('a67_02',(0,60,649,425)),'a69_01c':('a69_01',(0,90,600,470)),'a58_02c':('a58_02',(0,75,561,738)),'a58_12c':('a58_12',(28,38,700,715)),'a58_16c':('a58_16',(18,12,788,372)),'a58_13c':('a58_13',(30,20,715,690)),
'a59_03c':('a59_03',(225,0,800,768)),'a62_03c':('a62_03',(238,20,595,506)),'a64_02c':('a64_02',(10,10,803,560)),'a64_06c':('a64_06',(6,8,588,396)),'a64_11c':('a64_11',(6,6,794,372)),
'a67_09c':('a67_09',(480,560,900,900)),'a71_03c':('a71_03',(232,0,680,768)),'a73_04c':('a73_04',(160,0,642,450)),'a73_05c':('a73_05',(68,0,745,450)),'a73_06c':('a73_06',(405,4,796,446)),'a73_04m':('a73_04',(162,318,400,362)),'a73_04t':('a73_04',(262,222,395,300)),'a73_04b':('a73_04',(430,130,640,225)),
'a75_01c':('a75_01',(0,180,700,760)),'a60_f_hombre':('a60_foremost',(20,180,480,560)),'a60_f_carro':('a60_foremost',(60,300,690,690)),'a60_f_arriba':('a60_foremost',(180,0,726,260)),'a60_f_tel':('a60_foremost',(40,960,700,1054)),'a60_f_lema':('a60_foremost',(20,840,700,960)),'a70_10c':('a70_10',(0,0,0,0))}
V=['a55_04','a56_19','a56_20','a57_06','a58_21','a58_01','a58_02c','a58_12c','a59_03c','a60_foremost','a62_03c','a62_02','a64_06','a66_04','a67_06','a67_09','a68_01','a68_06','a68_04','a69_01','a70_01','a71_03c','a73_04c','a75_02','a65_mojica']
if __name__=='__main__':
    for k,(o,b) in C.items():
        if not os.path.exists(A+o+'.jpg'): print('falta',o); continue
        im=Image.open(A+o+'.jpg')
        if b==(0,0,0,0): b=(0,0,im.width,im.height//2-4)
        im.crop(b).save(A+k+'.jpg',quality=95)
    for v in V:
        if not os.path.exists(A+v+'.jpg'): print('falta v',v); continue
        subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-loop','1','-i',A+v+'.jpg','-t','14','-r','30','-vf',"scale='if(gt(a,1.5),1600,-2)':'if(gt(a,1.5),-2,1080)',pad=ceil(iw/2)*2:ceil(ih/2)*2",'-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',A+'v_'+v+'.mp4'])
