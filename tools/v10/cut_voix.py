import subprocess, json
C = {
 'k_z1':('kev',0.0,3.06,"POV : apocalypse zombie, jour 1."),
 'k_z2':('kev',3.10,4.90,"Les zombies te repèrent à l'odeur."),
 'k_z3':('kev',4.92,6.82,"Toi, t'as mis Imagination."),
 'k_z4':('kev',6.84,9.40,"Ils te courent après... mais pas pour te manger."),
 'k_z5':('kev',9.95,12.90,"Maintenant t'as une horde. Et ils veulent tous le lien."),
 'k_u1':('kev',13.0,16.26,"POV : t'es chauffeur VTC, et t'as mis Amber K."),
 'k_u2':('kev',16.28,17.70,"Elle habite à cinq minutes."),
 'k_u3':('kev',17.72,19.46,"Ça fait deux heures qu'on tourne."),
 'k_f1':('kev',19.50,22.27,"POV : ton petit frère a trouvé ton parfum."),
 'k_f2':('kev',22.28,26.08,"Quatorze pschitts. Sur lui, sur le canapé, sur le chien."),
 'k_f3':('kev',26.14,27.39,"Vanilla Exotica."),
 'k_f4':('kev',27.41,30.66,"Le chien a trois rendez-vous cette semaine. Toi, zéro."),
 'k_b1':('kev',30.69,33.50,"POV : premier repas chez les parents de ta copine."),
 'k_b2':('kev',33.68,34.66,"Instant Crush."),
 'k_b3':('kev',34.70,36.05,"Le mariage est en juin."),
 'a_u1':('audrey',0.0,2.42,"Oh, ça sent trop bon ici !"),
 'a_u2':('audrey',2.43,4.05,"Vous pouvez faire encore un tour ?"),
 'a_u3':('audrey',4.06,6.66,"Je vous mets cinq étoiles... mais je descends pas."),
 'a_f1':('audrey',6.66,8.42,"Pourquoi le chien sent la vanille ?!"),
 'a_b1':('audrey',8.43,11.48,"Mmh ! Il sent trop bon, lui ! C'est quoi ?"),
 'a_b2':('audrey',11.49,13.09,"Ma fille... épouse-le."),
 'm_z':('mehdi',0.0,2.40,"Frère... c'est quoi ton parfum ?"),
 'c_b':('manon',0.3,3.20,"Maman ! Ça fait deux semaines !"),
}
out = {}
for k,(src,s,e,txt) in C.items():
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(s),'-to',str(e),'-i',src+'.mp3','-af','atempo=1.25,afade=t=out:st=%f:d=0.04'%((e-s)/1.25-0.04),'-ar','44100','-ac','1',f'c_{k}.wav'],check=True)
    import wave; ww=wave.open(f'c_{k}.wav'); d=ww.getnframes()/ww.getframerate()
    out[k] = {'dur':d,'txt':txt}
json.dump(out, open('clips.json','w'), indent=1, ensure_ascii=False)
print({k:round(v['dur'],2) for k,v in out.items()})
