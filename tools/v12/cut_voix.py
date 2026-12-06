import subprocess, json, wave
C = {
 'k_e1':('kev',0.10,2.95,"POV : trois parfums, un seul escalator."),
 'k_e2':('kev',3.30,6.55,"Red Hibiscus... Imagination... Erba Pura."),
 'k_b1':('kev',6.86,9.90,"POV : t'as mis Musc Sucré pour aller à la boulangerie."),
 'k_b2':('kev',10.10,12.55,"Elle t'a embauché... pour rester devant la vitrine."),
 'k_p1':('kev',12.86,15.80,"POV : t'as mis Parisian Musc le jour du contrôle."),
 'k_p2':('kev',16.15,18.30,"Copie blanche. Dix-sept sur vingt."),
 'c_e':('chicadi',0.0,2.85,"Attends... redescends, remets le deuxième !"),
 'a_b':('audrey',0.0,3.44,"Monsieur... vous sentez meilleur que mes croissants."),
 'm_p':('mehdi',0.0,2.10,"Toi... tu t'assois au premier rang."),
}
out = {}
for k,(src,s,e,txt) in C.items():
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(s),'-to',str(e),'-i',src+'.mp3','-af','atempo=1.25,afade=t=out:st=%f:d=0.04'%((e-s)/1.25-0.04),'-ar','44100','-ac','1',f'c_{k}.wav'],check=True)
    ww=wave.open(f'c_{k}.wav'); d=ww.getnframes()/ww.getframerate()
    out[k] = {'dur':d,'txt':txt}
json.dump(out, open('clips.json','w'), indent=1, ensure_ascii=False)
print({k:round(v['dur'],2) for k,v in out.items()})
