import subprocess, json, wave
C = {
 'k_s1':('kev',0.0,3.10,"POV : ton pote soft launch sa nouvelle copine."),
 'k_s2':('kev',3.24,5.38,"Elle s'appelle... Fragamour."),
 'k_s3':('kev',5.46,7.25,"Ouais. Vanilla Powder."),
 'k_g1':('kev',7.40,10.55,"POV : t'as mis Ultimate Seduction avant la salle."),
 'k_g2':('kev',10.68,12.95,"Tout le monde fait la queue... à ta machine."),
 'k_g3':('kev',13.14,15.55,"Tu soulèves rien. Mais t'as trois numéros."),
 'k_c1':('kev',15.64,18.59,"POV : t'as mis Topaz avant d'aller chez le coiffeur."),
 'k_c2':('kev',18.62,21.77,"Elle a arrêté de couper. Elle renifle depuis dix minutes."),
 'k_c3':('kev',21.84,24.89,"Résultat : un dégradé... d'un seul côté."),
 'k_t1':('kev',24.92,28.74,"POV : trois heures de TGV, et t'as mis Imagination."),
 'k_t2':('kev',28.76,30.42,"Tu réponds : Marseille."),
 'k_t3':('kev',30.50,31.92,"Son billet : Paris-Lille."),
 'm_s':('mehdi',0.0,1.70,"Frère, elle a une sœur ?"),
 'm_g':('mehdi',1.82,4.24,"Frère, t'es venu t'entraîner ou te marier ?"),
 'c_s':('chicadi',0.0,1.05,"C'est qui ?!"),
 'c_t1':('chicadi',1.06,3.05,"Pardon... vous descendez où ?"),
 'c_t2':('chicadi',3.07,4.40,"Ah... moi aussi !"),
 'a_c':('audrey',0.0,2.80,"Attends... mmh... c'est quoi ce parfum ?"),
}
out = {}
for k,(src,s,e,txt) in C.items():
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(s),'-to',str(e),'-i',src+'.mp3','-af','atempo=1.25,afade=t=out:st=%f:d=0.04'%((e-s)/1.25-0.04),'-ar','44100','-ac','1',f'c_{k}.wav'],check=True)
    ww=wave.open(f'c_{k}.wav'); d=ww.getnframes()/ww.getframerate()
    out[k] = {'dur':d,'txt':txt}
json.dump(out, open('clips.json','w'), indent=1, ensure_ascii=False)
print({k:round(v['dur'],2) for k,v in out.items()})
