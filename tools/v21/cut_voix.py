# Découpe les voix du 18 déc. (horodatages de mots ElevenLabs) puis accélère x1.25. Lancer depuis le dossier de travail.
import subprocess, json, wave
C = {
 'k_t1': ('kev', 0.10, 4.45, "POV : la télécabine tombe en panne. Et t'es coincé avec un inconnu."),
 'k_t2': ('kev', 4.76, 6.66, "Douze minutes de silence gênant."),
 'k_t3': ('kev', 7.00, 10.62, "Alors, discrètement... un pschitt de Vanilla Powder."),
 'k_t4': ('kev', 10.87, 11.76, "Vanilla Powder."),
 'k_t5': ('kev', 12.62, 16.46, "En bas : deux cents skieurs bloqués. Lui : en vacances."),
 'k_y1': ('kev', 16.62, 20.80, "POV : le défi des yeux. Interdit de parler, en plein cours."),
 'k_y2': ('kev', 21.10, 23.32, "Message un : tu sens trop bon."),
 'k_y3': ('kev', 23.66, 25.64, "Message deux : c'est quoi, ce parfum ?"),
 'k_y4': ('kev', 25.75, 28.36, "Toi, avec les yeux : Red Hibiscus."),
 'k_y5': ('kev', 29.10, 32.29, "Le défi : perdu. Le prof : client."),
 'm_t1': ('mehdi', 0.05, 2.03, "Attends... c'est quoi, ce parfum ?"),
 'm_t2': ('mehdi', 2.20, 4.01, "Non non non. On n'est pas pressés."),
 'm_y1': ('mehdi', 4.06, 5.78, "Mademoiselle ! ... Attendez."),
 'm_y2': ('mehdi', 5.88, 8.04, "Toi, tu restes. Et tu me dis où l'acheter."),
 'c_y1': ('chicadi', 0.10, 2.27, "Quoi ?! Red Hibiscus ?!"),
}
out = {}
for k, (src, s, e, txt) in C.items():
    d = (e - s) / 1.25
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(s), '-to', str(e), '-i', src + '.mp3', '-af',
                    'atempo=1.25,afade=t=in:d=0.02,afade=t=out:st=%f:d=0.05' % (d - 0.05), '-ar', '44100', '-ac', '1', f'c_{k}.wav'], check=True)
    ww = wave.open(f'c_{k}.wav'); out[k] = {'dur': ww.getnframes() / ww.getframerate(), 'txt': txt, 'who': src}
json.dump(out, open('clips.json', 'w'), indent=1, ensure_ascii=False)
print({k: round(v['dur'], 2) for k, v in out.items()})
