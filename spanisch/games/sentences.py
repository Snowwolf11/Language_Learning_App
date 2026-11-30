"""Sätze für den Satz-Baumeister.

Format: (Deutsch, "Spanisch | Alternative | …")
Alle Alternativen bestehen aus denselben Wörtern in anderer Reihenfolge.
Schwerpunkt: Wortstellung (Pronomen, Verneinung, Reflexiv, Fragen).
"""

import re

NAMES = {"Laura", "Madrid", "México", "España", "Perú", "Colonia", "Pedro", "María", "Juan", "Ana"}

SENTENCES = [
    ("Ich sehe sie nicht.", "No la veo."),
    ("Ich gebe es ihm.", "Se lo doy."),
    ("Ich heiße Laura.", "Me llamo Laura."),
    ("Mir gefällt die Musik.", "Me gusta la música. | La música me gusta."),
    ("Wir haben nicht gegessen.", "No hemos comido."),
    ("Sag es mir nicht!", "¡No me lo digas!"),
    ("Ich stehe früh auf.", "Me levanto temprano. | Temprano me levanto."),
    ("Das ist ein rotes Auto.", "Es un coche rojo."),
    ("Ich habe dich gesehen.", "Te he visto."),
    ("Ich verstehe nichts.", "No entiendo nada."),
    ("Er ist sehr müde.", "Está muy cansado."),
    ("Wo ist der Bahnhof?", "¿Dónde está la estación?"),
    ("Ich habe keine Zeit.", "No tengo tiempo."),
    ("Uns gefallen die Hunde.", "Nos gustan los perros. | Los perros nos gustan."),
    ("Ich wasche mir die Hände.", "Me lavo las manos."),
    ("Gib es mir nicht!", "¡No me lo des!"),
    ("Ich kenne ihn nicht.", "No lo conozco."),
    ("Willst du einen Kaffee?", "¿Quieres un café?"),
    ("Ich habe es ihr gestern gesagt.", "Ayer se lo dije. | Se lo dije ayer."),
    ("Ich ziehe mich schnell an.", "Me visto rápido."),
    ("Setzt euch, bitte!", "Sentaos, por favor."),
    ("Mach dir keine Sorgen!", "¡No te preocupes!"),
    ("Gefällt dir das Buch?", "¿Te gusta el libro?"),
    ("Ruf mich später an!", "Llámame más tarde."),
    ("Ich gebe dir morgen das Buch.", "Mañana te doy el libro. | Te doy el libro mañana."),
    ("Ich will es dir erklären.", "Te lo quiero explicar."),
    ("Ich habe nie in Madrid gewohnt.", "Nunca he vivido en Madrid."),
    ("Hast du es schon gemacht?", "¿Ya lo has hecho? | ¿Lo has hecho ya?"),
    ("Wir gehen heute Abend ins Kino.", "Esta noche vamos al cine. | Vamos al cine esta noche."),
    ("Sie hat mir nichts gesagt.", "No me ha dicho nada."),
    ("Ich werde ihn morgen anrufen.", "Lo voy a llamar mañana. | Mañana lo voy a llamar."),
    ("Er duscht sich gerade.", "Se está duchando."),
    ("Das Wasser ist sehr kalt.", "El agua está muy fría."),
    ("Ich habe einen großartigen Freund.", "Tengo un gran amigo."),
    ("Es gibt viele Leute am Strand.", "Hay mucha gente en la playa. | En la playa hay mucha gente."),
    ("Mir tut der Kopf sehr weh.", "Me duele mucho la cabeza. | La cabeza me duele mucho."),
    ("Wir haben uns nicht gesehen.", "No nos hemos visto."),
    ("Ich weiß nicht, wo er ist.", "No sé dónde está."),
    ("Ich bin noch nicht fertig.", "Todavía no estoy listo. | No estoy listo todavía."),
    ("Er hat die Tür nicht geöffnet.", "No ha abierto la puerta."),
    ("Meiner Schwester schmecken keine Tomaten.",
     "A mi hermana no le gustan los tomates. | No le gustan los tomates a mi hermana."),
    ("Ich möchte, dass du mitkommst.", "Quiero que vengas conmigo."),
    ("Ich glaube nicht, dass er recht hat.", "No creo que tenga razón."),
    ("Als ich klein war, wohnte ich in Köln.",
     "Cuando era pequeño vivía en Colonia. | Vivía en Colonia cuando era pequeño."),
    ("Wir haben uns gestern im Park getroffen.",
     "Ayer nos encontramos en el parque. | Nos encontramos ayer en el parque. | Nos encontramos en el parque ayer."),
    ("Kannst du mir bitte helfen?", "¿Puedes ayudarme, por favor?"),
    ("Ich habe meine Schlüssel nicht gefunden.", "No he encontrado mis llaves."),
    ("Das Geschenk ist für meine Mutter.", "El regalo es para mi madre."),
    ("Ich lerne Spanisch, um in Mexiko zu arbeiten.", "Estudio español para trabajar en México."),
    ("Hoffentlich ist morgen gutes Wetter.", "Ojalá haga buen tiempo mañana. | Ojalá mañana haga buen tiempo."),
    ("Ich würde gern nach Peru reisen.", "Me gustaría viajar a Perú."),
    ("An deiner Stelle würde ich mit ihr sprechen.", "Yo que tú hablaría con ella."),
    ("Er hat mir das Buch noch nicht zurückgegeben.",
     "Todavía no me ha devuelto el libro. | No me ha devuelto el libro todavía."),
    ("Wir müssen um acht Uhr losgehen.", "Tenemos que salir a las ocho."),
    ("Was hast du am Wochenende gemacht?", "¿Qué hiciste el fin de semana?"),
    ("Ich lese gerade ein sehr interessantes Buch.", "Estoy leyendo un libro muy interesante."),
    ("Sie haben es uns nicht erzählt.", "No nos lo han contado."),
    ("Ich gebe es dir, wenn du kommst.", "Te lo doy cuando vengas. | Cuando vengas te lo doy."),
    ("Es ist wichtig, dass du viel schläfst.", "Es importante que duermas mucho."),
    ("Mein Bruder steht nie früh auf.", "Mi hermano nunca se levanta temprano."),
    ("Was machst du heute Abend?", "¿Qué haces esta noche?"),
    ("Wir haben ihnen die Wahrheit gesagt.", "Les hemos dicho la verdad."),
    ("Ich stehe nicht gern früh auf.", "No me gusta levantarme temprano."),
    ("Ich kann es nicht glauben.", "No lo puedo creer."),
    ("Wo hast du die Schlüssel hingelegt?", "¿Dónde has puesto las llaves?"),
    ("Wart ihr schon einmal in Spanien?",
     "¿Habéis estado alguna vez en España? | ¿Alguna vez habéis estado en España?"),
    ("Es regnete, als wir ankamen.", "Llovía cuando llegamos. | Cuando llegamos llovía."),
    ("Ich habe meinen Kaffee noch nicht getrunken.",
     "Todavía no he tomado mi café. | No he tomado mi café todavía."),
    ("Hier gibt es keine Apotheke.", "Aquí no hay ninguna farmacia. | No hay ninguna farmacia aquí."),
    ("Die Kinder spielen im Garten Fußball.", "Los niños juegan al fútbol en el jardín."),
    ("Ich habe mich sehr über deinen Besuch gefreut.", "Me he alegrado mucho de tu visita."),
    ("Er ist größer als sein Bruder.", "Es más alto que su hermano."),
    ("Wir haben keine Milch mehr.", "Ya no tenemos leche."),
    ("Ich esse lieber Fisch.", "Prefiero comer pescado."),
    ("Die Suppe schmeckt sehr gut.", "La sopa está muy rica."),
    ("Ich habe sie im Supermarkt gesehen.", "La vi en el supermercado."),
    ("Ich hoffe, dass es dir gut geht.", "Espero que estés bien."),
    ("Könnten Sie das Fenster schließen?", "¿Podría cerrar la ventana?"),
    ("Mein Vater arbeitet nicht mehr.", "Mi padre ya no trabaja."),
    ("Ich habe ihn nie gesehen.", "Nunca lo he visto."),
    ("Sie hat ihm einen Brief geschrieben.", "Le ha escrito una carta."),
    ("Morgen gehen wir an den Strand.", "Mañana vamos a la playa. | Vamos a la playa mañana."),
    ("Sie interessiert sich nicht für Politik.", "No le interesa la política."),
    ("Ich gehe jetzt.", "Me voy ahora. | Ahora me voy."),
    ("Wir bleiben heute zu Hause.", "Hoy nos quedamos en casa. | Nos quedamos en casa hoy."),
    ("Ich habe ihr Blumen geschenkt.", "Le he regalado flores."),
    ("Weißt du, wie spät es ist?", "¿Sabes qué hora es?"),
    ("Ich erinnere mich nicht an seinen Namen.", "No me acuerdo de su nombre."),
]


def _clean(sentence):
    return re.sub(r"[¿?¡!.,]", "", sentence).split()


def _norm_tokens(words):
    out = []
    for i, w in enumerate(words):
        out.append(w if (w in NAMES or i > 0) else w[0].lower() + w[1:])
    return out


def build():
    """Liste von dicts: de, display (erste Lösung mit Satzzeichen), tokens, solutions."""
    items = []
    for de, es in SENTENCES:
        variants = [v.strip() for v in es.split("|")]
        sols = [" ".join(_norm_tokens(_clean(v))).lower() for v in variants]
        tokens = _norm_tokens(_clean(variants[0]))
        items.append({"de": de, "display": variants[0], "tokens": tokens, "solutions": sols,
                      "question": variants[0].startswith("¿")})
    return items


ITEMS = build()
