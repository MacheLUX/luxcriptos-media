# Diseña la voz de cada personaje con una descripción (Qwen3-TTS VoiceDesign, Apache 2.0). No copia a ninguna persona real.
import torch,time,sys,soundfile as sf,os
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
A='Acento argentino rioplatense de Buenos Aires, habla espontánea y natural, como en una casa. '
P={
'joel':(A+'Nene (edad según el personaje), voz infantil aguda, pícaro, curioso y un poco dramático, con mucha emoción.','¡Mirá, mirá! ¿Viste eso? Te juro que el gallo me estaba esperando atrás del árbol. ¡No vuelvo más, abuela!'),
'mia':(A+'Nena (edad según el personaje), voz infantil femenina clara y dulce, segura, mandona y viva, con humor.','Escuchame bien, porque lo voy a decir una sola vez. Yo tengo un plan, y esta vez va a salir perfecto.'),
'uma':(A+'Nena (edad según el personaje) muy seria, voz infantil femenina, tono seco, plano y firme, como un guardia de seguridad.','No. Sin invitación no se puede pasar. Son las reglas, y las reglas las puse yo.'),
'alicia':(A+'Abuela (edad según el personaje), voz cálida, un poco ronca, cariñosa y expresiva, algo cantarina.','¡Ay, mi amor! Vení, sentate, que ya está la comida. ¿Cómo que no tenés hambre? ¡Si estás flaquito!'),
'oscar':(A+'Abuelo (edad según el personaje), voz grave, gastada, tranquila y bonachona, habla pausado con humor seco.','Bueno, tranquilos. En mis tiempos esto se arreglaba con un mate y una siesta. No pasa nada.'),
'mache':(A+'Hombre (edad según el personaje), voz masculina media, entusiasta, gracioso, exagerado como un gamer emocionado.','¡Vamos, equipo! ¡Esta la ganamos seguro! Tengo todo calculado, confíen en mí. ¿Qué puede salir mal?'),
'sergy':(A+'Hombre (edad según el personaje), voz masculina grave y suave, resignado, tierno, un poco torpe, habla despacio.','Bueno, a ver, no es tan difícil. Yo vivo acá, pago la luz, alguien me tiene que abrir la puerta.'),
'belen':(A+'Mujer (edad según el personaje), voz femenina alegre, enérgica, como conductora de un programa infantil de manualidades.','¡Hola, hola! ¡Hoy vamos a hacer algo hermoso! Pegamento, papelitos, y mucho, mucho brillo.'),
'claudio':(A+'Villano de dibujos animados, voz masculina áspera, rasposa y chillona como un gallo malvado, susurra con maldad y se ríe entre dientes.','Je, je, je. Por fin. Nadie sospecha de mí. Todos me quieren, y esta noche, ese patio va a ser mío.'),
'laisa':('Personaje de dibujos animados, cachorra grandota y tontita, voz femenina gangosa, dulce, bobalicona y feliz, arrastra las palabras. Español argentino.','¡Hola! ¡Hola! ¿Jugamos? ¿Eso es para mí? ¡Ay, me gusta, me gusta! ¿Qué era?'),
'monstruo':('Monstruo gigante de dibujos animados, voz masculina profundísima, cavernosa y lenta, pero triste y tierna. Español argentino.','Yo soy el guardián del castillo. Hace mil años que nadie viene a visitarme. ¿Querés quedarte un rato?'),
'sergia':(A+'Hombre (edad según el personaje) que finge voz de señora fina, falsete exagerado, ridículo y tembloroso, comedia.','Ay, hola, querida. Yo soy una señora muy fina, y vengo a la fiesta de las chicas.'),
'loro':('Loro que habla, voz chillona, nasal, rasposa y muy aguda, repite gritando como un loro de dibujos animados. Español.','¡Hola, hola! ¡Rrrr! ¡La papa, la papa! ¡Lorito quiere la papa!'),
}
if __name__=='__main__':
    m=Qwen3TTSModel.from_pretrained('/home/claude/qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
    for q in (sys.argv[1:] or P):
        for s in range(1):
            if os.path.exists(f'ref/{q}_{s}.wav') and not sys.argv[1:]:continue
            torch.manual_seed(s*7+3);t=time.time();w,r=m.generate_voice_design(max_new_tokens=190,text=P[q][1],language='Spanish',instruct=P[q][0]);sf.write(f'ref/{q}_{s}.wav',w[0],r);print(q,s,round(len(w[0])/r,1),'s en',round(time.time()-t),flush=True)
