# Diseña la voz de cada personaje con una descripción (Qwen3-TTS VoiceDesign, Apache 2.0). No copia a ninguna persona real.
import torch,time,sys,soundfile as sf,os
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
A='Acento argentino rioplatense de Buenos Aires, habla espontánea y natural, como en una casa. '
P={
'joel':(A+'Nene de siete años, voz infantil aguda, pícaro, curioso y un poco dramático, con mucha emoción.','¡Mirá, mirá! ¿Viste eso? Te juro que el gallo me estaba esperando atrás del árbol. ¡No vuelvo más, abuela!'),
'mia':(A+'Nena de ocho años, voz infantil femenina clara y dulce, segura, mandona y viva, con humor.','Escuchame bien, porque lo voy a decir una sola vez. Yo tengo un plan, y esta vez va a salir perfecto.'),
'uma':(A+'Nena de seis años muy seria, voz infantil femenina, tono seco, plano y firme, como un guardia de seguridad.','No. Sin invitación no se puede pasar. Son las reglas, y las reglas las puse yo.'),
'alicia':(A+'Abuela de sesenta y cinco años, voz cálida, un poco ronca, cariñosa y expresiva, algo cantarina.','¡Ay, mi amor! Vení, sentate, que ya está la comida. ¿Cómo que no tenés hambre? ¡Si estás flaquito!'),
'oscar':(A+'Abuelo de setenta años, voz grave, gastada, tranquila y bonachona, habla pausado con humor seco.','Bueno, tranquilos. En mis tiempos esto se arreglaba con un mate y una siesta. No pasa nada.'),
'mache':(A+'Hombre de treinta y cinco años, voz masculina media, entusiasta, gracioso, exagerado como un gamer emocionado.','¡Vamos, equipo! ¡Esta la ganamos seguro! Tengo todo calculado, confíen en mí. ¿Qué puede salir mal?'),
'sergy':(A+'Hombre de cuarenta años, voz masculina grave y suave, resignado, tierno, un poco torpe, habla despacio.','Bueno, a ver, no es tan difícil. Yo vivo acá, pago la luz, alguien me tiene que abrir la puerta.'),
'belen':(A+'Mujer de treinta y ocho años, voz femenina alegre, enérgica, como conductora de un programa infantil de manualidades.','¡Hola, hola! ¡Hoy vamos a hacer algo hermoso! Pegamento, papelitos, y mucho, mucho brillo.'),
'brisa':(A+'Chica de veinte años, voz femenina joven, brillante, rápida y divertida, como quien graba videos para redes.','¡Hola, gente! ¿Cómo están? Hoy les traigo un video buenísimo, no saben lo que pasó. ¡Quédense hasta el final!'),
'ale':(A+'Adolescente varón de dieciocho años, voz joven, relajada, canchera, un poco grave.','¡Eh, miren esto! La tiro para arriba, la agarro de espaldas, y adentro. ¡Punto! Soy un crack, posta.'),
'pifi':(A+'Chica adolescente, voz femenina aguda, coqueta, indignada y divertida, arrastra las vocales.','¡Ay, no, no, no! ¡Mis uñas! Me las hice hoy a la mañana. ¡Me muero, te juro que me muero!'),
'diego':(A+'Hombre de cuarenta y cinco años, voz masculina grave, cascarrabias, enojado, protestón, seco y autoritario, habla cortante.','¿Pero me están cargando? Esto es una falta de respeto. Yo quiero hablar con el encargado, ya mismo.'),
'rocio':(A+'Mujer de treinta y cinco años, voz femenina dulce, suave, pausada, como una profesora de taller artesanal.','Hola, bienvenidas al taller. Hoy hacemos velas con aroma a vainilla. Despacito, con mucho amor.'),
'theo':(A+'Nene chiquito de tres años, voz infantil muy aguda y tierna, habla mal, a punto de llorar, con puchero.','No, no, yo no quiero. ¡Mamá! El gallo me miró. ¡Es malo, mamá! ¡Upa!'),
'abiel':(A+'Voz infantil aguda de nene chico, clara y dulce, tranquilo, inteligente, un poco sabelotodo.','¡Miren! Lo busqué en el celu y no hay ninguna duda. Esto va a salir muy mal. ¡Yo solamente aviso!'),
'camilo':(A+'Nene de cinco años, voz infantil aguda, acelerado, cargoso, siempre a los gritos y sin aire, muy gracioso.','¡Mirá, mirá, mirá! ¡Yo primero! ¡A que no me agarrás! ¿Y ahora qué hacemos? ¡Dale, dale, vamos!'),
'caracol':('Caracol de dibujos animados, voz masculina nasal, lentísima, amable y somnolienta, arrastra las palabras. Español argentino.','Buenas tardes. No hay ningún apuro. Yo salí de mi casa en marzo, y ya casi estoy llegando.'),
'claudio':(A+'Villano de dibujos animados, voz masculina áspera, rasposa y chillona como un gallo malvado, susurra con maldad y se ríe entre dientes.','Je, je, je. Por fin. Nadie sospecha de mí. Todos me quieren, y esta noche, ese patio va a ser mío.'),
'laisa':('Personaje de dibujos animados, cachorra grandota y tontita, voz femenina gangosa, dulce, bobalicona y feliz, arrastra las palabras. Español argentino.','¡Hola! ¡Hola! ¿Jugamos? ¿Eso es para mí? ¡Ay, me gusta, me gusta! ¿Qué era?'),
'monstruo':('Monstruo gigante de dibujos animados, voz masculina profundísima, cavernosa y lenta, pero triste y tierna. Español argentino.','Yo soy el guardián del castillo. Hace mil años que nadie viene a visitarme. ¿Querés quedarte un rato?'),
'sergia':(A+'Hombre de cuarenta años que finge voz de señora fina, falsete exagerado, ridículo y tembloroso, comedia.','Ay, hola, querida. Yo soy una señora muy fina, y vengo a la fiesta de las chicas.'),
'loro':('Loro que habla, voz chillona, nasal, rasposa y muy aguda, repite gritando como un loro de dibujos animados. Español.','¡Hola, hola! ¡Rrrr! ¡La papa, la papa! ¡Lorito quiere la papa!'),
}
if __name__=='__main__':
    m=Qwen3TTSModel.from_pretrained('/home/claude/qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
    for q in (sys.argv[1:] or P):
        for s in range(int(os.environ.get('N','1'))):
            if os.path.exists(f'ref/{q}_{s}.wav') and not os.environ.get('YA'):continue
            torch.manual_seed(s*7+3);t=time.time();w,r=m.generate_voice_design(max_new_tokens=190,text=P[q][1],language='Spanish',instruct=P[q][0]);sf.write(f'ref/{q}_{s}.wav',w[0],r);print(q,s,round(len(w[0])/r,1),'s en',round(time.time()-t),flush=True)
