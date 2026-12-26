import sys; sys.path[:0]=['/home/claude/amd-videos/tools/v26','/home/claude/amd-videos/tools/v23','/home/claude/amd-videos/tools/v25']
import scenes4 as S; from scenes4 import *; from PIL import ImageEnhance
E.make_grain(); E.LOGO=E.logo_clean()
def cap(img,ws,on):
    f=font(SANS_M,54); sp=f.getlength(' '); x=540-(sum(f.getlength(w) for w in ws)+sp*(len(ws)-1))/2; L=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(L)
    for i,w in enumerate(ws): d.text((x,1455),w,font=f,fill=GOLD if i==on else IVORY); x+=f.getlength(w)+sp
    sh=L.filter(ImageFilter.GaussianBlur(9)); q=Image.new('RGBA',(W,H),(0,0,0,0)); q.putalpha(sh.getchannel('A').point(lambda v:min(255,int(v*2.6)))); img.alpha_composite(q); img.alpha_composite(L)
def T_(img,items):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); [put(L,txt(s,p,z,c,tr),540,y) for s,p,z,c,tr,y in items]
    sh=L.filter(ImageFilter.GaussianBlur(14)); q=Image.new('RGBA',(W,H),(0,0,0,0)); q.putalpha(sh.getchannel('A').point(lambda v:min(255,int(v*1.6)))); img.alpha_composite(q); img.alpha_composite(L)
G=(240,204,140)
D={'A':([('CE PARFUM EST',SANS_M,56,IVORY,9,320),('authentique',SERIF_I,170,G,0,440)],['Ce','parfum','est','authentique !'],3,.8),
'B':([],['dans','un','autre','vaporisateur.'],3,11),
'C':([('Imagination',SERIF_I,158,G,0,330),('DÉCANTE 50 ML',SANS_M,52,IVORY,8,455)],['Bergamote,','gingembre,','thé','noir.'],0,17),
'D':([('ET TOI ?',SANS_B,96,IVORY,6,340)],["t'es",'plutôt','décante,'],2,52)}
for k,(it,ws,on,t) in D.items():
    im=Image.open(f'/tmp/m{k}.png').convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA'); T_(im,it)
    if k=='B': put(im,txt("DU FLACON D'ORIGINE",SANS_M,40,IVORY,3),300,330); put(im,txt('au vaporisateur',SERIF_I,72,G),300,410)
    if k=='D':
        for x,n,l in ((300,'1','décante'),(775,'2','flacon entier')): put(im,txt(n,SANS_B,130,G),x,1255+0); put(im,txt(l,SERIF_I,62,IVORY),x,1360)
    im.alpha_composite(E.GRAIN[0]); cap(im,ws,on); overlay(im,t,60.5,'ÉPISODE 4 · LA DÉCANTE'); im.convert('RGB').save(f'/tmp/v{k}.png')
s=Image.new('RGB',(2160+90,1920//1+0),(255,255,255)); s=Image.new('RGB',(540*4+60,960),(20,18,18)); [s.paste(Image.open(f'/tmp/v{k}.png').resize((540,960),Image.LANCZOS),(i*560,0)) for i,k in enumerate('ABCD')]; s.save('/tmp/apercu.png')
