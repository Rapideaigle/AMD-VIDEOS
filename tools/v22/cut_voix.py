# Découpe les voix du 19 déc. (horodatages de mots ElevenLabs) puis accélère x1.25. Lancer depuis le dossier de travail.
import subprocess, json, wave
C = {
 'k_p1': ('kev', 0.10, 4.95, "POV : t'emmènes ta crush à la patinoire. Sauf que toi, tu sais pas patiner."),
 'k_p2': ('kev', 4.94, 6.90, "Vingt minutes, collé au mur."),
 'k_p3': ('kev', 6.97, 9.79, "Alors, plan B : un pschitt de Parisian Musc."),
 'k_p4': ('kev', 9.88, 12.81, "Pour répondre, tu lâches le mur : Parisian Musc."),
 'k_p5': ('kev', 12.85, 14.12, "Grosse erreur."),
 'k_p6': ('kev', 14.22, 15.80, "Et toute la patinoire te suit."),
 'k_p7': ('kev', 16.62, 20.27, "Ton parfum : un aimant. Toi : toujours pas de freins."),
 'k_b1': ('kev', 20.36, 23.69, "POV : ta copine te fait le Brr Basket de TikTok."),
 'k_b2': ('kev', 23.73, 26.22, "Et au fond... un flacon de Rosa Vento !"),
 'k_b3': ('kev', 26.27, 29.95, "Le panier : cinq étoiles. Toi : t'as eu des chaussettes."),
 'c_p1': ('chicadi', 0.05, 2.41, "Attends... c'est quoi, ce parfum ?"),
 'c_p2': ('chicadi', 2.44, 3.45, "Attends-moi !"),
 'n_b1': ('manon', 0.0, 2.19, "Des chaussettes toutes douces..."),
 'n_b2': ('manon', 2.22, 4.67, "Un plaid, un chocolat chaud..."),
 'n_b3': ('manon', 4.77, 6.85, "Et un baume à lèvres. Pour plus tard."),
 'n_b4': ('manon', 6.93, 10.10, "Non non, ça c'est le mien. C'est pour que le panier sente bon."),
}
out = {}
for k, (src, s, e, txt) in C.items():
    d = (e - s) / 1.25
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(s), '-to', str(e), '-i', src + '.mp3', '-af',
                    'atempo=1.25,afade=t=in:d=0.02,afade=t=out:st=%f:d=0.05' % (d - 0.05), '-ar', '44100', '-ac', '1', f'c_{k}.wav'], check=True)
    ww = wave.open(f'c_{k}.wav'); out[k] = {'dur': ww.getnframes() / ww.getframerate(), 'txt': txt, 'who': src}
json.dump(out, open('clips.json', 'w'), indent=1, ensure_ascii=False)
print({k: round(v['dur'], 2) for k, v in out.items()})
