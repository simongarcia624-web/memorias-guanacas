from comp import *
A='../13-cuanto-te-acordas/archivo/'
def R(s,b,n): a=Image.open(s).convert('RGB').crop(b); print(n,a.size,round(a.width/a.height,2)); a.save(A+n+'.jpg',quality=94)
R('antel.png',(140,0,1780,922),'s_antel'); R('maestro.png',(250,60,1410,712),'s_maestro'); R('baca.png',(255,90,1660,880),'s_baca'); R('kiko.png',(165,60,1030,547),'s_kiko')
R('gallito.png',(5,50,945,579),'s_gallito')
comp('chomo.png',(528,40,1070,880),A+'s_chomo.jpg',cx=1200); comp('chomo2.png',(245,18,1062,855),A+'s_chomo2.jpg',cx=960)
comp('dataman.png',(270,15,1665,1062),A+'s_dataman.jpg',cx=1240,maxw=1200)
comp(A+'mg11_arena_vuelo_color.jpg',(8,8,Image.open(A+'mg11_arena_vuelo_color.jpg').width-8,int(Image.open(A+'mg11_arena_vuelo_color.jpg').height*.93)),A+'s_lucha.jpg',cx=960,maxw=1700)
a=Image.open(A+'a67_01.jpg');comp(A+'a67_01.jpg',(0,0,a.width,int(a.height*.62)),A+'s_libertad.jpg',cx=960,maxw=1700)
comp(A+'p30_cherito_bus.jpg',(0,0,800,690),A+'s_cherito_bus.jpg',cx=960,maxw=1700)
R('ilo.png',(165,0,1760,1075),'_t')
comp('ilo.png',(165,0,1760,1075),A+'s_ilo_q.jpg',cx=1240,maxw=1210)
a=Image.open(A+'p24_burro.jpg').convert('RGB'); g=Image.new('RGB',(1920,1080),a.getpixel((4,4))); b=a.resize((int(a.width*1.08),int(a.height*1.08))); g.paste(b,(620,90)); g.save(A+'s_burro.jpg',quality=94)
comp('gordo1.png',(645,950,1272,1078),A+'s_gordo_lot.jpg',maxw=1700,cx=960,y=480)
