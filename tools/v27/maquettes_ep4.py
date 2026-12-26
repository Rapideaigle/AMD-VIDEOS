import sys,time; sys.path.insert(0,'/home/claude/amd-videos/tools/v27'); from studio import *
which=sys.argv[1]; q=float(sys.argv[2]) if len(sys.argv)>2 else 1; s=reset(int(810*q),int(1440*q),56); mats(); M.cap=mat('cap',(.02,.016,.014),.22,coat=.3); M.liq=liquid((.02,.70,.92),1.0); M.ston=mat('pierre',(.10,.075,.058),.55); noise_bump(M.ston,6,.25,(.17,.125,.09),.03)
stage(glowp=0); lights(.8)
if which=='A':
    halowall([(0,1.2,2.3,1.0)]); pedestal(0,0,1.75,.28,M.ston); group(orig(.74),(0,0,.28),(0,0,.32)); camera((0,-11.5,3.0),(0,0,2.05),66,2.8)
if which=='B':
    halowall([(-1.7,.9,2.0,.9),(1.7,1.1,2.0,.9)]); group(orig(.55,cap=False),(-1.28,.35,0),(0,0,.3)); group(vapo(.42,cap=False,label=False),(1.25,0,0),(0,0,-.1)); group(syringe(.55),(1.25,0,2.05)); camera((0,-15.5,3.0),(0,0,2.65),66,4)
if which=='C':
    halowall([(0,1.3,2.3,1.0)]); pedestal(0,.2,.95,.42,M.ston); group(vapo(.8),(0,.2,.42))
    group(citrus(.52),(-1.25,-.55,.50),(1.12,0,.35)); group(citrus(.5,False),(-1.65,.75,0)); group(ginger(.72),(1.45,.05,0),(0,0,-.35)); tealeaves(230,.8,-1.25,.6); camera((0,-14,3.1),(0,0,1.95),66,2.8)
if which=='D':
    halowall([(-1.7,1.4,1.9,.9),(1.7,1.2,2.0,.9)]); pedestal(-1.2,0,.78,.7,M.ston); pedestal(1.22,.15,1.12,.45,M.ston); group(vapo(.8),(-1.2,0,.7),(0,0,.12)); group(orig(.74),(1.22,.15,.45),(0,0,-.35)); camera((0,-16.5,2.9),(0,0,1.95),66,4)
t=time.time(); render(f'/tmp/m{which}.png'); print('T',which,time.time()-t)
