# Miniatures v2 de l'ép. 1 (17/11) : texte Anton posé sur les images générées (tools/image_gemini.py, consignes dans miniatures_ep1_v2.md).
# Usage : depuis un dossier contenant c1b.png c2.png (= c2_v3.png depuis le 19/11 : dormeur inconscient, gaz visible qui sort de la chaudière) c4.png : python3 essais/identite_fr/miniatures_ep1_v2.py

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','studio','fonts','anton','Anton-Regular.ttf')
def txt(d,xy,s,size,fill,anchor='mm',stroke=10):
    f=ImageFont.truetype(F,size); d.text(xy,s,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill='black')
def base(p):
    return Image.open(p).convert('RGB').resize((1280,720),Image.LANCZOS)
Y=(255,214,10); W=(255,255,255); R=(230,40,30)
# A : c2 deux panneaux
im=base('c2.png'); d=ImageDraw.Draw(im)
txt(d,(380,92),"ÇA SENT",120,W); txt(d,(1010,92),"ÇA, NON",120,Y)
im.save('A_ca_sent.png')
# B : c1b famille
im=base('c1b.png'); d=ImageDraw.Draw(im)
d.ellipse((1005,25,1245,365),outline=R,width=14)
txt(d,(400,95),"SANS ODEUR",140,Y); 
im.save('B_sans_odeur.png')
# C : c1b variante texte
im=base('c1b.png'); d=ImageDraw.Draw(im)
txt(d,(400,80),"ILS NE SENTENT",96,W); txt(d,(400,185),"RIEN",130,Y)
im.save('C_rien.png')
# D : c4 rue
im=base('c4.png'); d=ImageDraw.Draw(im)
txt(d,(640,120),"UNE SEULE NUIT",130,W)
im.save('D_nuit.png')
