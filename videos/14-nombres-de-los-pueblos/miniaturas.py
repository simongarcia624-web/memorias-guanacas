"""Miniaturas del video 14 con cuadros reales de archivo (Ilobasco 1946, café 1945, Izalco 1945). Correr desde la raíz."""
import sys; sys.path.insert(0, 'herramientas'); src=open('videos/12-nacio-el-mismo-anio-que-vos/miniaturas.py').read().split("im = foto(")[0]
exec(src)
A='/tmp/h/'; V='videos/14-nombres-de-los-pueblos/'
def textos(im, et='SE LLAMA ASÍ'):
    d=ImageDraw.Draw(im); X=44
    b=M.texto(d,(X,88),'¿POR QUÉ',124,'white',borde=9)
    b=M.texto(d,(X-4,b[3]+6),'TU PUEBLO',158,(255,214,0),borde=11)
    M.etiqueta(im,(X,b[3]+30),'SE LLAMA ASÍ?',96); M.bandera(im)
im=foto('m_ilo.jpg',(0,0.02,1,0.86),380,color=1.3,brillo=1.08); degrade(im,390,800); guardar(im,'miniatura_a.jpg')
im=foto('m_cafe.jpg',(0.05,0,1,0.9),420,color=1.25,brillo=1.15); degrade(im,430,760); guardar(im,'miniatura_b.jpg')
im=foto('m_izalco.jpg',(0,0,1,0.86),380,color=1.2,brillo=1.08); degrade(im,390,800); guardar(im,'miniatura_c.jpg')
