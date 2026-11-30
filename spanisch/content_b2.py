"""B2-Lektionen (Erklärungen auf Deutsch, Übungen mit Übersetzung).

Wird von ``content.py`` am Ende geladen (nutzt dessen HTML-Helfer).
Reihenfolge = Lernreihenfolge: Jede Lektion baut auf der vorherigen auf
(Plusquamperfekt → Subjuntivo imperfecto → si-Sätze → Modus-Wahl →
indirekte Rede → Passiv → „werden“).
"""

import re

from .content import p, h2, hl, table, conj, box, examples
from .extra_a1 import M, G


def RA(ans):
    """Subjuntivo imperfecto: akzeptiert neben der -ra- auch die -se-Form."""
    words = ans.split()
    for i, w in enumerate(words):
        if len(w) > 4 and re.search(r"ra(s|mos|is|n)?$", w):
            k = w.rfind("ra")
            alt = words[:i] + [w[:k] + "se" + w[k + 2:]] + words[i + 1:]
            return [ans, " ".join(alt)]
    raise ValueError(ans)


B2_TOPICS = []

# ==========================================================================
# 1. Plusquamperfekt & Vermutungen
# ==========================================================================

B2_TOPICS.append(dict(
    id="pluscuamperfecto", level="B2", icon="⏪",
    title="Plusquamperfekt & Vermutungen",
    subtitle="había salido · habré terminado · estará en casa",
    html=(
        p("Auf B2-Niveau erzählst du nicht mehr nur, was passiert ist – du ordnest Ereignisse zeitlich "
          "zueinander und drückst Vermutungen aus. Dafür brauchst du drei zusammengesetzte Zeiten, "
          "alle mit <b>haber</b> + Partizip.")
        + h2("Pretérito pluscuamperfecto – die Vorvergangenheit")
        + p("<b>haber im Imperfecto</b> + Partizip. Es beschreibt, was <b>vor</b> einem anderen Ereignis "
            "in der Vergangenheit schon abgeschlossen war.")
        + conj([("haber (Imperfecto) + salido", ["hab|ía", "hab|ías", "hab|ía",
                                                  "hab|íamos", "hab|íais", "hab|ían"])])
        + examples([
            ("Cuando llegamos, el tren ya " + hl("había salido") + ".",
             "Als wir ankamen, war der Zug schon abgefahren."),
            ("Nunca " + hl("había visto") + " algo así.", "Ich hatte so etwas noch nie gesehen."),
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Im Deutschen heißt es mal <i>hatte</i>, mal <i>war</i> (<i>war abgefahren</i>). "
              "Im Spanischen <b>immer haber</b>: <i>había salido, había ido, se había ido</i>.")
        + box("tip", "Nicht übertreiben",
              "Für eine einfache Abfolge reicht das Indefinido: <i>Comí y luego salí.</i> "
              "Das Pluscuamperfecto brauchst du nur, wenn du in der Erzählung <b>zurückspringst</b>.")
        + h2("Futuro perfecto – „werde … haben“")
        + p("<b>haber im Futuro</b> (habré, habrás, habrá, habremos, habréis, habrán) + Partizip:")
        + table(["Funktion", "Beispiel"], [
            ["Bis zu einem Zeitpunkt in der Zukunft abgeschlossen",
             "Para el lunes " + hl("habré terminado") + " el informe."],
            ["Vermutung über die jüngste Vergangenheit (= hat wohl …)",
             "No contesta. " + hl("Habrá salido") + "."],
        ])
        + h2("Vermutungen – das „wohl“ des Spanischen")
        + p("Wo das Deutsche <i>wohl, wahrscheinlich, vermutlich</i> sagt, verschiebt das Spanische einfach "
            "die Zeit um eine Stufe in die Zukunft:")
        + table(["Vermutung über …", "Zeit", "Beispiel"], [
            ["die Gegenwart", "Futuro", "¿Dónde está Ana? – " + hl("Estará") + " en casa. <i>(Sie ist wohl zu Hause.)</i>"],
            ["gerade Vergangenes", "Futuro perfecto", hl("Habrá perdido") + " el bus. <i>(Er hat wohl den Bus verpasst.)</i>"],
            ["die Vergangenheit", "Condicional", hl("Serían") + " las tres. <i>(Es war wohl drei Uhr.)</i>"],
        ])
        + box("warn", "Unregelmäßige Partizipien",
              "hacer → <b>hecho</b> · decir → <b>dicho</b> · ver → <b>visto</b> · escribir → <b>escrito</b> · "
              "poner → <b>puesto</b> · volver → <b>vuelto</b> · romper → <b>roto</b> · abrir → <b>abierto</b> · "
              "morir → <b>muerto</b> · resolver → <b>resuelto</b>")
        + box("memo", "Merke",
              "Zwischen <i>haber</i> und Partizip steht nichts: <i>Ya lo <b>había hecho</b></i> – "
              "nie <i>*había ya hecho</i>.")
    ),
    exercises=[
        G("Cuando llegamos a la estación, el tren ya ___. (salir)", "había salido",
          "Das Abfahren lag <b>vor</b> dem Ankommen → Pluscuamperfecto: <b>había salido</b>.",
          "Als wir am Bahnhof ankamen, war der Zug schon abgefahren."),
        G("Nunca ___ una película tan mala. (yo, ver)", "había visto",
          "Erfahrung bis zu einem Punkt in der Vergangenheit; <i>ver</i> → <b>visto</b>.",
          "Ich hatte noch nie so einen schlechten Film gesehen."),
        G("No vino a la fiesta porque ___ enferma. (ponerse, ella)", "se había puesto",
          "Grund, der vorher lag → <b>se había puesto</b> (Pronomen vor <i>haber</i>; poner → puesto).",
          "Sie kam nicht zur Party, weil sie krank geworden war."),
        M("Als ich ankam, waren schon alle gegangen.",
          ["Cuando llegué, ya se habían ido todos.", "Cuando llegué, ya estaban idos todos.",
           "Cuando llegué, ya se fueron todos."],
          "Cuando llegué, ya se habían ido todos.",
          "Vorvergangenheit → Pluscuamperfecto – auch bei Bewegungsverben immer mit <b>haber</b>.",
          "irse = weggehen · todos = alle"),
        G("Me dijo que ya ___ la carta. (escribir, él)", "había escrito",
          "<i>escribir</i> → <b>escrito</b> (unregelmäßig).",
          "Er sagte mir, dass er den Brief schon geschrieben hatte."),
        G("Antes de 2020 nosotros nunca ___ en México. (estar)", "habíamos estado",
          "Erfahrung vor einem Zeitpunkt in der Vergangenheit → <b>habíamos estado</b>.",
          "Vor 2020 waren wir nie in Mexiko gewesen."),
        G("¿Ya ___ cuando os llamé? (cenar, vosotros)", "habíais cenado",
          "vosotros → <b>habíais</b> + cenado.",
          "Hattet ihr schon zu Abend gegessen, als ich euch anrief?"),
        G("Vimos que los niños ___ la ventana. (romper)", "habían roto",
          "<i>romper</i> → <b>roto</b> (unregelmäßig).",
          "Wir sahen, dass die Kinder das Fenster kaputt gemacht hatten."),
        M("Ich hatte den Schlüssel vergessen.",
          ["Había olvidado la llave.", "Estaba olvidado la llave.", "Hube olvidado la llave."],
          "Había olvidado la llave.",
          "Pluscuamperfecto = <b>haber im Imperfecto</b> + Partizip. (<i>hube</i> ist veraltet.)",
          "olvidar = vergessen · la llave = der Schlüssel"),
        M("Cuando llegó la policía, el ladrón ya ___.", ["había huido", "huyó", "huía"], "había huido",
          "Die Flucht lag vor der Ankunft der Polizei (<i>ya</i>!) → Pluscuamperfecto.",
          "Als die Polizei kam, war der Dieb schon geflohen."),
        M("Ayer ___ a mi abuela y luego fui al cine.", ["visité", "había visitado"], "visité",
          "Einfache Abfolge in der Erzählung → Indefinido. Pluscuamperfecto nur beim Zurückspringen.",
          "Gestern habe ich meine Oma besucht und bin danach ins Kino gegangen."),
        M("Tenía hambre porque no ___ nada en todo el día.", ["había comido", "habrá comido", "comía"],
          "había comido", "Ursache, die vor dem Zustand lag → Pluscuamperfecto.",
          "Er hatte Hunger, weil er den ganzen Tag nichts gegessen hatte."),
        G("Le pregunté si ___ el libro que le presté. (leer, él)", "había leído",
          "<i>leer</i> → <b>leído</b> (mit Akzent).",
          "Ich fragte ihn, ob er das Buch gelesen hatte, das ich ihm geliehen hatte."),
        G("Cuando llegué, mis padres ya ___ del viaje. (volver)", "habían vuelto",
          "<i>volver</i> → <b>vuelto</b>.",
          "Als ich ankam, waren meine Eltern schon von der Reise zurückgekommen."),
        M("Hatte er dir das schon gesagt?",
          ["¿Ya te lo había dicho?", "¿Ya te lo había decido?", "¿Te lo había ya dicho?"],
          "¿Ya te lo había dicho?",
          "<i>decir</i> → <b>dicho</b>; Pronomen vor <i>haber</i>, nichts zwischen <i>haber</i> und Partizip.",
          "decir = sagen"),
        G("Para el lunes ya ___ el informe. (yo, terminar)", "habré terminado",
          "Bis zu einem Zeitpunkt in der Zukunft abgeschlossen → Futuro perfecto: <b>habré terminado</b>.",
          "Bis Montag werde ich den Bericht fertig haben."),
        G("Dentro de diez años, los científicos ___ una solución. (encontrar)", "habrán encontrado",
          "Futuro perfecto: <b>habrán</b> + encontrado.",
          "In zehn Jahren werden die Wissenschaftler eine Lösung gefunden haben."),
        M("Mañana a estas horas ya ___ a Lima.", ["habremos llegado", "habíamos llegado", "llegamos"],
          "habremos llegado", "Zukunft, zu der etwas schon abgeschlossen ist → Futuro perfecto.",
          "Morgen um diese Zeit werden wir schon in Lima angekommen sein."),
        M("Marta no contesta. ___ el móvil en casa.", ["Habrá dejado", "Había dejado", "Dejará"],
          "Habrá dejado",
          "Vermutung über gerade Vergangenes → Futuro perfecto (= sie hat es wohl … gelassen).",
          "Marta geht nicht ran. Sie hat ihr Handy wohl zu Hause gelassen."),
        M("¿Dónde está Pedro? – No sé, ___ en la oficina.", ["estará", "estaría", "estuvo"], "estará",
          "Vermutung über die Gegenwart → Futuro: <b>estará</b> (= er ist wohl …).",
          "Wo ist Pedro? – Keine Ahnung, er ist wohl im Büro."),
        M("¿Qué hora es? – No llevo reloj, ___ las tres.", ["serán", "son", "fueron"], "serán",
          "Vermutung über die Gegenwart → Futuro: <b>serán</b>.",
          "Wie spät ist es? – Ich habe keine Uhr dabei, es wird wohl drei sein."),
        M("Cuando volvió a casa, ___ las dos de la mañana.", ["serían", "serán", "habrán sido"], "serían",
          "Vermutung über die Vergangenheit → Condicional: <b>serían</b> (= es war wohl …).",
          "Als er nach Hause kam, war es wohl zwei Uhr morgens."),
        G("Todavía no ha llegado. ___ el autobús. (perder, él)", "Habrá perdido",
          "Vermutung über gerade Vergangenes → Futuro perfecto: <b>habrá perdido</b>.",
          "Er ist noch nicht da. Er hat wohl den Bus verpasst."),
        M("Er ist wohl krank.", ["Estará enfermo.", "Será enfermo.", "Estaría enfermo."], "Estará enfermo.",
          "Vermutung Gegenwart → Futuro; <i>enfermo</i> ist ein Zustand → <b>estar</b>.",
          "enfermo = krank"),
        M("Sie wird es wohl vergessen haben.",
          ["Se le habrá olvidado.", "Se le había olvidado.", "Se le olvidará."], "Se le habrá olvidado.",
          "„wird … haben“ als Vermutung über Vergangenes → Futuro perfecto.",
          "olvidársele algo a alguien = jemandem entfallen"),
        G("Ella nunca ___ tanto miedo. (pasar)", "había pasado",
          "Erfahrung bis zu einem Punkt in der Vergangenheit → <b>había pasado</b>.",
          "Sie hatte noch nie so viel Angst gehabt."),
        M("Cuando abrí la caja, vi que alguien ya la ___.", ["había abierto", "había abrido", "abrió"],
          "había abierto", "<i>abrir</i> → <b>abierto</b> (unregelmäßig); vorher geschehen → Pluscuamperfecto.",
          "Als ich die Kiste öffnete, sah ich, dass jemand sie schon geöffnet hatte."),
    ],
))

# ==========================================================================
# 2. Subjuntivo imperfecto
# ==========================================================================

B2_TOPICS.append(dict(
    id="subj_imperfecto", level="B2", icon="🌙",
    title="Subjuntivo imperfecto",
    subtitle="Quería que vinieras – Wünsche, Zweifel und „als ob“",
    html=(
        p("Du kennst den Subjuntivo presente (<i>Quiero que vengas</i>). Steht der Hauptsatz in der "
          "<b>Vergangenheit</b> oder im <b>Condicional</b>, brauchst du seine Vergangenheitsform: "
          "<i>Quería que <b>vinieras</b></i>.")
        + h2("Bildung: aus dem Indefinido")
        + p("3. Person Plural Indefinido nehmen, <b>-ron</b> streichen, Endung anhängen: "
            "<b>-ra, -ras, -ra, -ramos, -rais, -ran</b>. Damit sind alle Unregelmäßigkeiten des "
            "Indefinido automatisch dabei.")
        + conj([
            ("hablar (hablaron)", ["habla|ra", "habla|ras", "habla|ra", "hablá|ramos", "habla|rais", "habla|ran"]),
            ("tener (tuvieron)", ["tuvie|ra", "tuvie|ras", "tuvie|ra", "tuvié|ramos", "tuvie|rais", "tuvie|ran"]),
            ("ser / ir (fueron)", ["fue|ra", "fue|ras", "fue|ra", "fué|ramos", "fue|rais", "fue|ran"]),
        ])
        + p("Weitere: dijeron → <b>dijera</b> · hicieron → <b>hiciera</b> · pudieron → <b>pudiera</b> · "
            "supieron → <b>supiera</b> · durmieron → <b>durmiera</b> · pidieron → <b>pidiera</b> · "
            "leyeron → <b>leyera</b> · trajeron → <b>trajera</b>")
        + box("memo", "Zwei gleichwertige Formen",
              "Statt <b>-ra</b> gibt es auch <b>-se</b>: <i>hablara = hablase, tuviera = tuviese</i>. "
              "Beide sind richtig; <i>-ra</i> ist häufiger, besonders in Lateinamerika. "
              "In den Übungen zählen beide.")
        + box("warn", "Akzent bei nosotros",
              "Die nosotros-Form trägt immer einen Akzent: <i>habl<b>á</b>ramos, tuvi<b>é</b>ramos, "
              "fu<b>é</b>ramos</i>.")
        + h2("Wann? – Die Zeitenfolge")
        + p("Die Auslöser sind dieselben wie beim Subjuntivo presente (Wunsch, Gefühl, Bewertung, Zweifel, "
            "<i>para que</i> …). Entscheidend ist die Zeit im Hauptsatz:")
        + table(["Hauptsatz", "Nebensatz", "Beispiel"], [
            ["Presente, Futuro, Imperativ", "Subj. presente", "Quiero que " + hl("vengas") + "."],
            ["Indefinido, Imperfecto", "Subj. imperfecto", "Quería que " + hl("vinieras") + "."],
            ["Condicional", "Subj. imperfecto", "Me gustaría que " + hl("vinieras") + "."],
        ])
        + h2("Feste Verwendungen")
        + table(["Ausdruck", "Beispiel"], [
            ["<b>como si</b> (als ob) – immer Subj. imperfecto",
             "Habla como si " + hl("fuera") + " el jefe."],
            ["<b>ojalá</b> + Subj. imperfecto = unwahrscheinlicher Wunsch",
             "¡Ojalá " + hl("tuviera") + " más tiempo!"],
            ["<b>quisiera</b> = sehr höfliches „ich möchte“", hl("Quisiera") + " hablar con el director."],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Der Subjuntivo imperfecto entspricht oft dem deutschen <b>Konjunktiv II</b>: "
              "<i>als ob er der Chef <b>wäre</b></i> → <i>como si <b>fuera</b> el jefe</i>; "
              "<i>wenn ich doch Zeit <b>hätte</b></i> → <i>ojalá <b>tuviera</b> tiempo</i>.")
        + box("tip", "Gleiches Subjekt? Dann Infinitiv",
              "Wie im Präsens: <i>Quería <b>ir</b></i> (ich wollte gehen) – aber "
              "<i>Quería que <b>fueras</b></i> (ich wollte, dass du gehst).")
    ),
    exercises=[
        G("Quería que tú ___ conmigo. (venir)", RA("vinieras"),
          "Hauptsatz in der Vergangenheit → Subj. imperfecto. vinieron → <b>vinieras</b>.",
          "Ich wollte, dass du mit mir kommst."),
        G("Mis padres querían que yo ___ medicina. (estudiar)", RA("estudiara"),
          "estudiaron → <b>estudiara</b>.", "Meine Eltern wollten, dass ich Medizin studiere."),
        G("Me pidió que le ___ la verdad. (decir, yo)", RA("dijera"),
          "dijeron → <b>dijera</b>.", "Er bat mich, ihm die Wahrheit zu sagen."),
        G("El profesor nos dijo que ___ los deberes. (hacer, nosotros)", RA("hiciéramos"),
          "Aufforderung in der Vergangenheit; hicieron → <b>hiciéramos</b> (Akzent bei nosotros!).",
          "Der Lehrer sagte uns, wir sollten die Hausaufgaben machen."),
        G("No creía que ___ verdad. (ser)", RA("fuera"),
          "Zweifel in der Vergangenheit; ser → <b>fuera</b>.", "Ich glaubte nicht, dass es wahr war."),
        G("Era importante que todos ___ a tiempo. (llegar)", RA("llegaran"),
          "Bewertung in der Vergangenheit → <b>llegaran</b>.", "Es war wichtig, dass alle pünktlich ankamen."),
        G("Me alegré de que ___ buen tiempo. (hacer)", RA("hiciera"),
          "Gefühl in der Vergangenheit → <b>hiciera</b>.", "Ich freute mich, dass schönes Wetter war."),
        G("Le di dinero para que ___ un taxi. (tomar, él)", RA("tomara"),
          "<i>para que</i> + Vergangenheit → <b>tomara</b>.", "Ich gab ihm Geld, damit er ein Taxi nimmt."),
        G("Habla como si ___ el jefe. (ser, él)", RA("fuera"),
          "<b>como si</b> → immer Subj. imperfecto, auch wenn der Hauptsatz im Präsens steht.",
          "Er redet, als ob er der Chef wäre."),
        G("Me miró como si no me ___. (conocer, ella)", RA("conociera"),
          "como si → <b>conociera</b>.", "Sie sah mich an, als ob sie mich nicht kennen würde."),
        G("¡Ojalá ___ más tiempo! (tener, yo)", RA("tuviera"),
          "<i>ojalá</i> + Subj. imperfecto = unwahrscheinlicher Wunsch → <b>tuviera</b>.",
          "Wenn ich doch nur mehr Zeit hätte!"),
        G("___ hablar con el director, por favor. (querer, yo)", ["Quisiera"],
          "Sehr höflich: <b>quisiera</b> (feste Form, nur mit -ra).",
          "Ich würde gern mit dem Direktor sprechen."),
        G("No había nadie que ___ hablar alemán. (saber)", RA("supiera"),
          "Nicht existierende Person + Vergangenheit → <b>supiera</b> (supieron).",
          "Es gab niemanden, der Deutsch sprechen konnte."),
        G("Buscábamos un piso que ___ terraza. (tener)", RA("tuviera"),
          "Gesuchte, unbekannte Sache + Vergangenheit → <b>tuviera</b>.",
          "Wir suchten eine Wohnung mit Terrasse."),
        G("Les prohibieron que ___ en el parque. (jugar, ellos)", RA("jugaran"),
          "Verbot in der Vergangenheit → <b>jugaran</b>.", "Man verbot ihnen, im Park zu spielen."),
        G("Te dije que no ___ tanto. (beber, tú)", RA("bebieras"),
          "Aufforderung in der Vergangenheit → <b>bebieras</b>.",
          "Ich habe dir gesagt, du sollst nicht so viel trinken."),
        G("Fue una pena que no ___ venir. (poder, vosotros)", RA("pudierais"),
          "pudieron → <b>pudierais</b>.", "Es war schade, dass ihr nicht kommen konntet."),
        G("Esperaba que me ___. (llamar, tú)", RA("llamaras"),
          "Hoffnung in der Vergangenheit → <b>llamaras</b>.", "Ich hatte gehofft, dass du mich anrufst."),
        G("Me sorprendió que ___ tan pronto. (irse, ellos)", RA("se fueran"),
          "irse: fueron → <b>se fueran</b>.", "Es überraschte mich, dass sie so früh gingen."),
        G("Nos aconsejó que ___ el museo. (visitar, nosotros)", RA("visitáramos"),
          "visitaron → <b>visitáramos</b> (Akzent!).", "Er riet uns, das Museum zu besuchen."),
        G("Me pidieron que ___ la puerta. (cerrar, yo)", RA("cerrara"),
          "cerraron → <b>cerrara</b> – kein Stammwechsel, weil das Indefinido keinen hat.",
          "Sie baten mich, die Tür zu schließen."),
        G("Queríamos que el niño ___ un poco. (dormir)", RA("durmiera"),
          "durmieron → <b>durmiera</b> (o → u wie im Indefinido).",
          "Wir wollten, dass das Kind ein bisschen schläft."),
        G("El médico le recomendó que ___ más fruta. (comer, él)", RA("comiera"),
          "Empfehlung in der Vergangenheit → <b>comiera</b>.", "Der Arzt empfahl ihm, mehr Obst zu essen."),
        G("Necesitaba a alguien que me ___. (ayudar)", RA("ayudara"),
          "Unbekannte, gesuchte Person + Vergangenheit → <b>ayudara</b>.",
          "Ich brauchte jemanden, der mir hilft."),
        G("Les pedí que ___ menos ruido. (hacer, ellos)", RA("hicieran"),
          "hicieron → <b>hicieran</b>.", "Ich bat sie, weniger Lärm zu machen."),
        G("No me gustó que me ___ eso. (decir, tú)", RA("dijeras"),
          "Gefühl in der Vergangenheit → <b>dijeras</b>.", "Es gefiel mir nicht, dass du mir das gesagt hast."),
        G("Le pedí que me ___ el libro. (traer, él)", RA("trajera"),
          "trajeron → <b>trajera</b>.", "Ich bat ihn, mir das Buch mitzubringen."),
        G("Era necesario que ___ el contrato. (leer, ellos)", RA("leyeran"),
          "leyeron → <b>leyeran</b> (y wie im Indefinido).", "Es war nötig, dass sie den Vertrag lasen."),
        G("Se fue antes de que ___ los demás. (llegar)", RA("llegaran"),
          "<i>antes de que</i> → immer Subjuntivo; Vergangenheit → <b>llegaran</b>.",
          "Er ging, bevor die anderen ankamen."),
        G("Dudaba que el plan ___ a funcionar. (ir)", RA("fuera"),
          "Zweifel in der Vergangenheit; ir → <b>fuera</b> (wie ser).",
          "Ich bezweifelte, dass der Plan funktionieren würde."),
        M("Quiero que vengas. → Quería que ___.", ["vengas", "vinieras", "venías"], "vinieras",
          "Hauptsatz in der Vergangenheit → Subj. imperfecto.", "Ich wollte, dass du kommst."),
        M("Me gustaría que ___ a mi boda.", ["vengas", "vinieras", "vendrías"], "vinieras",
          "Nach dem Condicional (<i>me gustaría</i>) → Subj. imperfecto.",
          "Ich fände es schön, wenn du zu meiner Hochzeit kämst."),
        M("Es importante que ___ la verdad.", ["digas", "dijeras"], "digas",
          "Hauptsatz im <b>Präsens</b> → Subj. presente.", "Es ist wichtig, dass du die Wahrheit sagst."),
        M("Era importante que ___ la verdad.", ["digas", "dijeras"], "dijeras",
          "Hauptsatz in der <b>Vergangenheit</b> → Subj. imperfecto.",
          "Es war wichtig, dass du die Wahrheit sagst."),
        M("Als ob er nichts wüsste.",
          ["Como si no supiera nada.", "Como si no sepa nada.", "Como si no sabría nada."],
          "Como si no supiera nada.", "<b>como si</b> → immer Subj. imperfecto.", "saber = wissen"),
        M("Welche Form ist richtig? (tener, nosotros)", ["tuviéramos", "tuvieramos", "teniéramos"],
          "tuviéramos", "Stamm aus dem Indefinido (<i>tuvieron</i>) und Akzent bei nosotros.",
          "tener = haben"),
        M("Ich hätte gern einen Kaffee.", ["Quisiera un café.", "Quiera un café.", "Quería que un café."],
          "Quisiera un café.", "<b>Quisiera</b> = sehr höfliches „ich möchte / hätte gern“.",
          "querer = wollen"),
        M("Ella quería ___ a París.", ["ir", "que fuera"], "ir",
          "Gleiches Subjekt (sie wollte – sie fährt) → Infinitiv, kein Subjuntivo.",
          "Sie wollte nach Paris fahren."),
        M("Welche Form bedeutet dasselbe wie „hablara“?", ["hablase", "hablaría", "hablaba"], "hablase",
          "Die <b>-se</b>-Form ist gleichwertig: hablara = hablase. (<i>hablaría</i> ist Condicional.)",
          "Beide Formen sind korrekt; -ra ist häufiger."),
        M("¡Ojalá ___ aquí ahora! (Das ist unmöglich.)", ["estés", "estuvieras"], "estuvieras",
          "Unmöglicher Wunsch → Subj. imperfecto. Realistische Hoffnung → presente: <i>Ojalá estés bien.</i>",
          "Wenn du doch jetzt hier wärst!"),
    ],
))

# ==========================================================================
# 3. Bedingungssätze
# ==========================================================================

B2_TOPICS.append(dict(
    id="si_saetze", level="B2", icon="🔮",
    title="Bedingungssätze mit si",
    subtitle="Wenn ich Zeit hätte … – real, irreal, verpasst",
    html=(
        p("Mit <b>si</b> (wenn) baust du Bedingungen. Es gibt drei Typen – je nachdem, wie "
          "<b>wahrscheinlich</b> die Bedingung ist und <b>wann</b> sie gilt.")
        + table(["Typ", "si + …", "Hauptsatz", "Beispiel"], [
            ["1 · real", "Presente", "Presente / Futuro / Imperativ",
             "Si " + hl("llueve") + ", me " + hl("quedo") + " en casa."],
            ["2 · irreal (jetzt)", "Subj. imperfecto", "Condicional",
             "Si " + hl("tuviera") + " dinero, " + hl("viajaría") + "."],
            ["3 · irreal (früher)", "Subj. pluscuamperfecto", "Condicional compuesto",
             "Si " + hl("hubiera estudiado") + ", " + hl("habría aprobado") + "."],
        ])
        + h2("Die neuen Formen für Typ 3")
        + p("<b>Subj. pluscuamperfecto</b> = hubiera + Partizip, "
            "<b>Condicional compuesto</b> = habría + Partizip:")
        + conj([
            ("hubiera + ido", ["hubie|ra", "hubie|ras", "hubie|ra",
                               "hubié|ramos", "hubie|rais", "hubie|ran"]),
            ("habría + ido", ["habr|ía", "habr|ías", "habr|ía",
                              "habr|íamos", "habr|íais", "habr|ían"]),
        ])
        + p("Im Hauptsatz von Typ 3 darfst du statt <i>habría</i> auch <i>hubiera</i> sagen: "
            "<i>Si lo hubiera sabido, <b>hubiera</b> venido.</i> – sehr häufig in der gesprochenen Sprache.")
        + box("warn", "Die goldene Regel",
              "Nach <b>si</b> (= wenn) steht <b>nie Futuro und nie Condicional</b>:<br>"
              "✗ <i>Si tendría tiempo …</i> &nbsp; ✓ <i>Si <b>tuviera</b> tiempo …</i><br>"
              "✗ <i>Si lloverá …</i> &nbsp; ✓ <i>Si <b>llueve</b> …</i>")
        + h2("Gemischte Typen")
        + p("Bedingung in der Vergangenheit, Folge in der Gegenwart – oder umgekehrt:")
        + examples([
            ("Si " + hl("hubiera estudiado") + " medicina, ahora " + hl("sería") + " médico.",
             "Hätte ich Medizin studiert, wäre ich jetzt Arzt."),
            ("Si no " + hl("fuera") + " tan tímido, se lo " + hl("habría dicho") + ".",
             "Wäre er nicht so schüchtern, hätte er es ihr gesagt."),
        ])
        + h2("Andere Bedingungs-Konjunktionen (+ Subjuntivo)")
        + table(["Konjunktion", "Bedeutung", "Beispiel"], [
            ["siempre que / con tal de que", "sofern, solange", "Te ayudo siempre que me " + hl("invites") + "."],
            ["a no ser que", "es sei denn", "Iremos, a no ser que " + hl("llueva") + "."],
            ["en caso de que", "falls", "En caso de que " + hl("haya") + " problemas, llámame."],
            ["de + haber + Partizip", "hätte ich …", "De " + hl("haberlo sabido") + ", no habría venido."],
        ])
        + box("de", "Deutsch vs. Spanisch: „wenn“",
              "Deutsches <i>wenn</i> ist doppeldeutig. <b>si</b> = Bedingung (vielleicht). "
              "<b>cuando</b> = Zeitpunkt (sicher): <i>Wenn ich nach Hause komme, rufe ich an</i> → "
              "<i><b>Cuando</b> llegue a casa, te llamo.</i>")
        + box("tip", "si = „ob“",
              "In indirekten Fragen heißt <i>si</i> „ob“ – dann sind alle Zeiten erlaubt: "
              "<i>No sé si <b>vendrá</b>.</i> (Ich weiß nicht, ob er kommt.)")
    ),
    exercises=[
        G("Si ___ buen tiempo mañana, iremos a la playa. (hacer)", "hace",
          "Typ 1 (real): si + <b>Präsens</b> – nie Futuro nach si.",
          "Wenn morgen schönes Wetter ist, fahren wir an den Strand."),
        M("Si ___ tiempo, te llamaré.", ["tengo", "tendré", "tuviera"], "tengo",
          "Typ 1: si + Präsens → Futuro. Nach <i>si</i> nie Futuro!", "Wenn ich Zeit habe, rufe ich dich an."),
        M("Si llueve, ___ en casa.", ["nos quedamos", "nos quedaríamos", "nos quedáramos"], "nos quedamos",
          "Typ 1: Präsens auch im Hauptsatz möglich.", "Wenn es regnet, bleiben wir zu Hause."),
        G("Si ves a Juan, ___ recuerdos de mi parte. (dar, tú, Imperativ + le)", "dale",
          "Typ 1 mit Imperativ im Hauptsatz: <b>dale</b>.", "Wenn du Juan siehst, grüß ihn von mir."),
        G("Si ___ dinero, compraría una casa en la playa. (tener, yo)", RA("tuviera"),
          "Typ 2 (irreal, Gegenwart): si + Subj. imperfecto → <b>tuviera</b>.",
          "Wenn ich Geld hätte, würde ich ein Haus am Strand kaufen."),
        G("Si yo fuera tú, no lo ___. (hacer)", "haría",
          "Hauptsatz von Typ 2 → Condicional: <b>haría</b>.", "Wenn ich du wäre, würde ich es nicht tun."),
        G("Si ___ más cerca, te visitaríamos más. (vivir, tú)", RA("vivieras"),
          "Typ 2 → <b>vivieras</b>.", "Wenn du näher wohnen würdest, würden wir dich öfter besuchen."),
        G("¿Qué harías si te ___ la lotería? (tocar)", RA("tocara"),
          "Typ 2 → <b>tocara</b> (tocarle a uno la lotería = im Lotto gewinnen).",
          "Was würdest du tun, wenn du im Lotto gewinnen würdest?"),
        G("Si mi hermano ___ aquí, nos ayudaría. (estar)", RA("estuviera"),
          "Typ 2 → <b>estuviera</b> (estuvieron).", "Wenn mein Bruder hier wäre, würde er uns helfen."),
        G("Si ___ hablar chino, trabajaría en Pekín. (saber, yo)", RA("supiera"),
          "Typ 2 → <b>supiera</b> (supieron).", "Wenn ich Chinesisch könnte, würde ich in Peking arbeiten."),
        G("Si no ___ tan tarde, iríamos al cine. (ser)", RA("fuera"),
          "Typ 2 → <b>fuera</b>.", "Wenn es nicht so spät wäre, würden wir ins Kino gehen."),
        G("Si tuviera tiempo, ___ un libro. (escribir, yo)", "escribiría",
          "Hauptsatz Typ 2 → Condicional: <b>escribiría</b>.", "Wenn ich Zeit hätte, würde ich ein Buch schreiben."),
        G("Si pudieras, ¿dónde ___? (vivir, tú)", "vivirías",
          "Hauptsatz Typ 2 → <b>vivirías</b>.", "Wenn du könntest, wo würdest du wohnen?"),
        G("Si yo ___ rico, viajaría por todo el mundo. (ser)", RA("fuera"),
          "Typ 2 → <b>fuera</b>.", "Wenn ich reich wäre, würde ich um die ganze Welt reisen."),
        M("Wenn ich du wäre …", ["Si yo fuera tú …", "Si yo sería tú …", "Si yo sea tú …"], "Si yo fuera tú …",
          "Nach <i>si</i> nie Condicional (<i>*si sería</i>) und nie Subj. presente (<i>*si sea</i>).",
          "ser = sein"),
        M("Si ___ más, aprobarías.", ["estudiaras", "estudiarías", "estudies"], "estudiaras",
          "Typ 2: si + Subj. imperfecto.", "Wenn du mehr lernen würdest, würdest du bestehen."),
        G("Si ___ antes, habríamos cogido el tren. (salir, nosotros)", RA("hubiéramos salido"),
          "Typ 3 (verpasste Chance): si + Subj. pluscuamperfecto → <b>hubiéramos salido</b>.",
          "Wenn wir früher losgegangen wären, hätten wir den Zug erwischt."),
        G("Si me lo hubieras dicho, te ___. (ayudar, yo)", ["habría ayudado", "hubiera ayudado", "hubiese ayudado"],
          "Hauptsatz Typ 3 → <b>habría ayudado</b> (auch <i>hubiera ayudado</i>).",
          "Wenn du es mir gesagt hättest, hätte ich dir geholfen."),
        G("Si ___ el despertador, no habría llegado tarde. (oír, yo)", RA("hubiera oído"),
          "Typ 3 → <b>hubiera oído</b> (oír → oído).",
          "Wenn ich den Wecker gehört hätte, wäre ich nicht zu spät gekommen."),
        G("Si hubiéramos tenido tiempo, ___ el museo. (visitar)",
          ["habríamos visitado", "hubiéramos visitado", "hubiésemos visitado"],
          "Hauptsatz Typ 3 → <b>habríamos visitado</b>.",
          "Wenn wir Zeit gehabt hätten, hätten wir das Museum besucht."),
        G("Si ellos ___ más cuidado, no habría pasado nada. (tener)", RA("hubieran tenido"),
          "Typ 3 → <b>hubieran tenido</b>.", "Wenn sie vorsichtiger gewesen wären, wäre nichts passiert."),
        G("No ___ el examen si no hubieras estudiado. (aprobar, tú)",
          ["habrías aprobado", "hubieras aprobado", "hubieses aprobado"],
          "Hauptsatz Typ 3 (kann auch vorne stehen) → <b>habrías aprobado</b>.",
          "Du hättest die Prüfung nicht bestanden, wenn du nicht gelernt hättest."),
        M("Wenn ich das gewusst hätte, wäre ich gekommen.",
          ["Si lo hubiera sabido, habría venido.", "Si lo habría sabido, habría venido.",
           "Si lo sabía, vendría."],
          "Si lo hubiera sabido, habría venido.",
          "Typ 3: si + <b>hubiera</b> + Partizip, Hauptsatz <b>habría</b> + Partizip. Nach si nie <i>habría</i>.",
          "saber = wissen · venir = kommen"),
        M("Si hubiera visto el semáforo, no ___ el accidente.", ["habría tenido", "tendría", "había tenido"],
          "habría tenido", "Folge in der Vergangenheit → Condicional compuesto.",
          "Wenn er die Ampel gesehen hätte, hätte er den Unfall nicht gehabt."),
        M("Si hubieras venido, te ___ divertido.", ["habrías", "habías", "habrás"], "habrías",
          "Hauptsatz Typ 3 → <b>habrías</b> + Partizip.", "Wenn du gekommen wärst, hättest du Spaß gehabt."),
        M("Wenn ich nicht krank gewesen wäre, wäre ich zur Party gegangen.",
          ["Si no hubiera estado enfermo, habría ido a la fiesta.",
           "Si no habría estado enfermo, habría ido a la fiesta.",
           "Si no estuviera enfermo, iría a la fiesta."],
          "Si no hubiera estado enfermo, habría ido a la fiesta.",
          "Vergangenes, das nicht passiert ist → Typ 3. Die dritte Option spricht über jetzt (Typ 2).",
          "enfermo = krank · la fiesta = die Party"),
        M("Si hubiera estudiado medicina, ahora ___ médico.", ["sería", "habría sido", "fuera"], "sería",
          "Gemischt: Bedingung in der Vergangenheit, Folge <b>jetzt</b> (ahora) → einfacher Condicional.",
          "Wenn ich Medizin studiert hätte, wäre ich jetzt Arzt."),
        M("Si no fuera tan tímido, ayer se lo ___ dicho.", ["habría", "había", "habrá"], "habría",
          "Gemischt: dauerhafte Eigenschaft (Typ 2) + Folge in der Vergangenheit (ayer) → <b>habría dicho</b>.",
          "Wenn er nicht so schüchtern wäre, hätte er es ihr gestern gesagt."),
        M("Wenn ich nach Hause komme, rufe ich dich an. (Das passiert sicher.)",
          ["Cuando llegue a casa, te llamo.", "Si llego a casa, te llamo."],
          "Cuando llegue a casa, te llamo.",
          "Sicheres Ereignis = Zeitpunkt → <b>cuando</b> + Subjuntivo. <i>si</i> nur für echte Bedingungen.",
          "llegar = ankommen"),
        M("No sé si Ana ___ mañana.", ["vendrá", "venga", "viniera"], "vendrá",
          "Hier heißt <i>si</i> „ob“ (indirekte Frage) → normale Zeiten, auch Futuro.",
          "Ich weiß nicht, ob Ana morgen kommt."),
        M("Me preguntó si ___ ayudarle.", ["podría", "pudiera", "podré"], "podría",
          "<i>si</i> = ob → Condicional ist hier richtig.", "Er fragte mich, ob ich ihm helfen könnte."),
        G("De ___ la verdad, no habría venido. (saber, Infinitiv Perfekt)", "haber sabido",
          "Kurzform: <b>de + haber + Partizip</b> = si hubiera sabido.",
          "Hätte ich die Wahrheit gewusst, wäre ich nicht gekommen."),
        M("Te dejo el coche ___ me lo devuelvas mañana.", ["siempre que", "si no", "aunque"], "siempre que",
          "<b>siempre que</b> + Subjuntivo = sofern, vorausgesetzt dass.",
          "Ich leihe dir das Auto, vorausgesetzt, du gibst es mir morgen zurück."),
        M("Iremos de excursión, ___ llueva.", ["a no ser que", "si", "porque"], "a no ser que",
          "<b>a no ser que</b> + Subjuntivo = es sei denn.", "Wir machen einen Ausflug, es sei denn, es regnet."),
        M("___ necesites algo, llámame.", ["En caso de que", "Si", "Porque"], "En caso de que",
          "<b>en caso de que</b> + Subjuntivo. (<i>si</i> bräuchte den Indikativ: si necesitas.)",
          "Falls du etwas brauchst, ruf mich an."),
    ],
))

# ==========================================================================
# 4. Indikativ oder Subjuntivo?
# ==========================================================================

B2_TOPICS.append(dict(
    id="ind_subj", level="B2", icon="🔍",
    title="Indikativ oder Subjuntivo?",
    subtitle="Meinung, Relativsätze, Zeitsätze, aunque",
    html=(
        p("Die Formen kennst du – jetzt geht es um die Entscheidung. Die Grundidee: "
          "<b>Indikativ</b> für das, was der Sprecher als <b>Tatsache</b> hinstellt (bekannt, erlebt, behauptet). "
          "<b>Subjuntivo</b> für das, was <b>nicht als Tatsache</b> gilt (gewünscht, bezweifelt, "
          "noch nicht eingetreten, unbekannt) – und für Bewertungen.")
        + h2("1 · Meinung und Gewissheit")
        + table(["Indikativ", "Subjuntivo"], [
            ["Creo / pienso / me parece que " + hl("tiene") + " razón.",
             "No creo / no pienso que " + hl("tenga") + " razón."],
            ["Es verdad / está claro / es evidente que " + hl("miente") + ".",
             "No es verdad que " + hl("mienta") + ". · Es posible que " + hl("mienta") + "."],
            ["Sé que " + hl("viene") + ".", "Puede que " + hl("venga") + ". · No es que no " + hl("quiera") + "…"],
        ])
        + h2("2 · Relativsätze: Gibt es das?")
        + table(["Bekannt, existiert → Indikativ", "Gesucht, unbekannt, existiert nicht → Subjuntivo"], [
            ["Tengo un amigo que " + hl("habla") + " ruso.", "Busco a alguien que " + hl("hable") + " ruso."],
            ["Hice lo que me " + hl("dijiste") + ".", "Haz lo que " + hl("quieras") + "."],
            ["Hay alguien que lo " + hl("sabe") + ".", "No hay nadie que lo " + hl("sepa") + "."],
        ])
        + h2("3 · Zeitsätze: schon passiert oder noch nicht?")
        + p("<b>cuando, en cuanto, hasta que, mientras, después de que</b>: Gewohnheit oder Vergangenheit → "
            "Indikativ; Zukunft → Subjuntivo.")
        + examples([
            ("Cuando " + hl("voy") + " a Madrid, visito el Prado.", "Wenn ich nach Madrid fahre (immer) …"),
            ("Cuando " + hl("vaya") + " a Madrid, visitaré el Prado.", "Wenn ich nach Madrid fahre (künftig) …"),
        ])
        + p("<b>antes de que</b> steht <b>immer</b> mit Subjuntivo: <i>Vete antes de que " + hl("llueva") + ".</i>")
        + h2("4 · aunque: Tatsache oder Annahme?")
        + examples([
            ("Aunque " + hl("llueve") + ", salgo.", "Obwohl es regnet (es regnet wirklich), gehe ich raus."),
            ("Aunque " + hl("llueva") + ", saldré.", "Selbst wenn es regnet (vielleicht), gehe ich raus."),
        ])
        + h2("5 · Immer Subjuntivo")
        + table(["Auslöser", "Beispiel"], [
            ["Zweck: para que, a fin de que", "Te lo digo para que lo " + hl("sepas") + "."],
            ["sin que", "Se fue sin que nadie lo " + hl("viera") + "."],
            ["Bedingung: con tal de que, a no ser que, en caso de que", "Ven, con tal de que no " + hl("llegues") + " tarde."],
            ["Gefühl & Bewertung: me molesta que, es normal que", "Es normal que " + hl("estés") + " nervioso."],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Das Deutsche zeigt diesen Unterschied fast nie an – <i>„Ich suche jemanden, der Russisch spricht“</i> "
              "ist grammatisch gleich wie <i>„Ich kenne jemanden, der …“</i>. Frag dich deshalb immer: "
              "<b>Stelle ich das als Tatsache hin?</b> Ja → Indikativ. Nein → Subjuntivo.")
        + box("warn", "Begründen ≠ bewerten",
              "<i>porque, ya que, como</i> (weil, da) begründen mit einer Tatsache → <b>Indikativ</b>: "
              "<i>No voy porque <b>estoy</b> cansado.</i>")
    ),
    exercises=[
        M("Pienso que el examen ___ fácil.", ["será", "sea"], "será",
          "Positive Meinung (pienso que) → Indikativ.", "Ich denke, dass die Prüfung leicht wird."),
        M("No pienso que el examen ___ fácil.", ["será", "sea"], "sea",
          "Verneinte Meinung = Zweifel → Subjuntivo.", "Ich glaube nicht, dass die Prüfung leicht wird."),
        M("Es evidente que ___ cansado.", ["está", "esté"], "está",
          "Feststellung einer Tatsache (es evidente, está claro, es verdad que) → Indikativ.",
          "Es ist offensichtlich, dass er müde ist."),
        M("No es verdad que ___ tanto dinero.", ["gana", "gane"], "gane",
          "Verneinte Feststellung → Subjuntivo.", "Es stimmt nicht, dass er so viel Geld verdient."),
        M("Es posible que ___ más tarde.", ["llueve", "llueva"], "llueva",
          "Möglichkeit (es posible / es probable que) → Subjuntivo.", "Es ist möglich, dass es später regnet."),
        M("Me parece que ___ una buena idea.", ["es", "sea"], "es",
          "Meinung (me parece que) → Indikativ.", "Mir scheint, dass es eine gute Idee ist."),
        M("No me parece que ___ una buena idea.", ["es", "sea"], "sea",
          "Verneinte Meinung → Subjuntivo.", "Ich finde nicht, dass es eine gute Idee ist."),
        M("Está claro que nadie ___ la respuesta.", ["sabe", "sepa"], "sabe",
          "Gewissheit (está claro que) → Indikativ.", "Es ist klar, dass niemand die Antwort weiß."),
        M("Sé que ___ razón.", ["tienes", "tengas"], "tienes",
          "Wissen (sé que) → Indikativ.", "Ich weiß, dass du recht hast."),
        M("Puede que ___ razón.", ["tienes", "tengas"], "tengas",
          "<b>puede que</b> (vielleicht) → Subjuntivo.", "Vielleicht hast du recht."),
        M("No es que no ___, es que no puedo.", ["quiero", "quiera"], "quiera",
          "<b>no es que</b> + Subjuntivo: Man weist einen vermuteten Grund zurück.",
          "Es ist nicht so, dass ich nicht will – ich kann einfach nicht."),
        M("Tengo un amigo que ___ ruso.", ["habla", "hable"], "habla",
          "Bekannte, existierende Person → Indikativ.", "Ich habe einen Freund, der Russisch spricht."),
        M("Busco a alguien que ___ ruso.", ["habla", "hable"], "hable",
          "Gesuchte, unbekannte Person → Subjuntivo.", "Ich suche jemanden, der Russisch spricht."),
        M("No hay nadie que ___ hacerlo.", ["puede", "pueda"], "pueda",
          "Existiert nicht (no hay nadie / nada que) → Subjuntivo.", "Es gibt niemanden, der das machen kann."),
        M("Haz lo que ___.", ["quieres", "quieras"], "quieras",
          "„was auch immer du willst“ – offen, unbestimmt → Subjuntivo.", "Mach, was du willst."),
        M("Hice lo que me ___.", ["dijiste", "dijeras"], "dijiste",
          "Konkret Gesagtes, Tatsache → Indikativ.", "Ich habe getan, was du mir gesagt hast."),
        G("¿Conoces algún restaurante que ___ abierto los lunes? (estar)", "esté",
          "Gesucht, Existenz unklar (¿algún …?) → Subjuntivo: <b>esté</b>.",
          "Kennst du ein Restaurant, das montags geöffnet hat?"),
        G("Quiero un coche que no ___ mucha gasolina. (gastar)", "gaste",
          "Gewünschte Eigenschaft, noch kein konkretes Auto → <b>gaste</b>.",
          "Ich will ein Auto, das nicht viel Benzin verbraucht."),
        G("Vivo en una casa que ___ un jardín enorme. (tener)", "tiene",
          "Reale, bekannte Sache → Indikativ: <b>tiene</b>.", "Ich wohne in einem Haus, das einen riesigen Garten hat."),
        M("Ich suche eine Wohnung, die einen Balkon hat.",
          ["Busco un piso que tenga balcón.", "Busco un piso que tiene balcón.", "Busco un piso quien tenga balcón."],
          "Busco un piso que tenga balcón.",
          "Gesuchte Wohnung → Subjuntivo; für Sachen nie <i>quien</i>.", "el piso = die Wohnung"),
        M("Cuando ___ a Madrid, te llamaré.", ["llego", "llegue", "llegaré"], "llegue",
          "<i>cuando</i> + Zukunft → Subjuntivo – nie Futuro!", "Wenn ich in Madrid ankomme, rufe ich dich an."),
        M("Cuando ___ a Madrid, siempre visito el Prado.", ["voy", "vaya"], "voy",
          "Gewohnheit (siempre) → Indikativ.", "Wenn ich nach Madrid fahre, besuche ich immer den Prado."),
        M("Cuando ___ pequeño, vivía en Bilbao.", ["era", "fuera"], "era",
          "Vergangenheit, Tatsache → Indikativ.", "Als ich klein war, wohnte ich in Bilbao."),
        M("Siempre me llama cuando ___ problemas.", ["tiene", "tenga"], "tiene",
          "Gewohnheit, Regel → Indikativ.", "Er ruft mich immer an, wenn er Probleme hat."),
        G("En cuanto ___, avísame. (terminar, tú)", "termines",
          "<b>en cuanto</b> (sobald) + Zukunft → Subjuntivo: <b>termines</b>.",
          "Sobald du fertig bist, sag mir Bescheid."),
        G("Esperaré hasta que ___ el autobús. (llegar)", "llegue",
          "<b>hasta que</b> + Zukunft → Subjuntivo: <b>llegue</b> (g → gu vor e).",
          "Ich warte, bis der Bus kommt."),
        G("Tenemos que irnos antes de que ___ a llover. (empezar)", "empiece",
          "<b>antes de que</b> → immer Subjuntivo: <b>empiece</b> (e → ie, z → c).",
          "Wir müssen los, bevor es anfängt zu regnen."),
        M("Después de que ___ la película, iremos a cenar.", ["termine", "termina"], "termine",
          "Zukunft (iremos) → Subjuntivo.", "Nachdem der Film zu Ende ist, gehen wir essen."),
        M("Mientras ___ en esta casa, harás lo que yo diga.", ["vives", "vivas"], "vivas",
          "<i>mientras</i> = solange (Bedingung, Zukunft) → Subjuntivo.",
          "Solange du in diesem Haus wohnst, tust du, was ich sage."),
        M("Aunque ___, salimos. (Es regnet gerade.)", ["llueve", "llueva"], "llueve",
          "<i>aunque</i> + Indikativ = Tatsache (obwohl).", "Obwohl es regnet, gehen wir raus."),
        M("Aunque ___ mañana, saldremos. (Wir wissen es noch nicht.)", ["llueve", "llueva"], "llueva",
          "<i>aunque</i> + Subjuntivo = Möglichkeit (selbst wenn).", "Selbst wenn es morgen regnet, gehen wir raus."),
        M("Aunque me lo ___ mil veces, no te creo.", ["juras", "jures"], "jures",
          "Hypothetisch, unerheblich → Subjuntivo.", "Auch wenn du es mir tausendmal schwörst, glaube ich dir nicht."),
        M("A pesar de que ___ mucho, no aprobó.", ["estudió", "estudie"], "estudió",
          "Tatsache in der Vergangenheit → Indikativ.", "Obwohl er viel gelernt hat, hat er nicht bestanden."),
        G("Te lo digo para que lo ___. (saber, tú)", "sepas",
          "<b>para que</b> → immer Subjuntivo: <b>sepas</b>.", "Ich sage es dir, damit du es weißt."),
        G("Se fue sin que nadie lo ___. (ver)", RA("viera"),
          "<b>sin que</b> → immer Subjuntivo; Vergangenheit → <b>viera</b>.", "Er ging, ohne dass ihn jemand sah."),
        G("Puedes venir con tal de que no ___ tarde. (llegar, tú)", "llegues",
          "<b>con tal de que</b> → Subjuntivo: <b>llegues</b>.",
          "Du kannst kommen, solange du nicht zu spät kommst."),
        G("En caso de que ___ problemas, llámame. (haber)", "haya",
          "<b>en caso de que</b> → Subjuntivo; haber → <b>haya</b>.", "Falls es Probleme gibt, ruf mich an."),
        M("Lo hago ___ me ayudes.", ["con tal de que", "porque", "ya que"], "con tal de que",
          "Nur <i>con tal de que</i> verlangt den Subjuntivo; <i>porque / ya que</i> (weil) stehen mit Indikativ.",
          "Ich mache es, vorausgesetzt, du hilfst mir."),
        M("No voy ___ estoy cansado.", ["porque", "para que", "sin que"], "porque",
          "Begründung mit Tatsache → <b>porque</b> + Indikativ.", "Ich gehe nicht, weil ich müde bin."),
        G("Es normal que ___ nervioso antes de un examen. (estar, tú)", "estés",
          "Bewertung → Subjuntivo: <b>estés</b>.", "Es ist normal, dass du vor einer Prüfung nervös bist."),
        G("Me molesta que la gente ___ en el cine. (hablar)", "hable",
          "Gefühl → Subjuntivo: <b>hable</b>.", "Es stört mich, dass die Leute im Kino reden."),
    ],
))

# ==========================================================================
# 5. Indirekte Rede
# ==========================================================================

B2_TOPICS.append(dict(
    id="indirekte_rede", level="B2", icon="💬",
    title="Indirekte Rede",
    subtitle="Dijo que vendría – Zeitverschiebung, Fragen, Aufforderungen",
    html=(
        p("Wer wiedergibt, was jemand gesagt hat, muss oft die Zeiten verschieben – fast genau wie im Englischen.")
        + h2("Einleitung im Präsens: nichts ändert sich")
        + examples([("„Estoy cansado.“ → Dice que " + hl("está") + " cansado.", "Er sagt, er ist müde.")])
        + h2("Einleitung in der Vergangenheit: eine Stufe zurück")
        + table(["Direkte Rede", "→", "Indirekte Rede (dijo que …)"], [
            ["Presente: <i>estoy</i>", "→", "Imperfecto: " + hl("estaba")],
            ["Perfecto / Indefinido: <i>he ido / fui</i>", "→", "Pluscuamperfecto: " + hl("había ido") + " (Indefinido bleibt oft)"],
            ["Futuro: <i>vendré</i>", "→", "Condicional: " + hl("vendría")],
            ["ir a: <i>voy a ir</i>", "→", hl("iba a") + " ir"],
            ["Subj. presente: <i>que vengas</i>", "→", "Subj. imperfecto: que " + hl("vinieras")],
            ["Imperfecto, Pluscuamp., Condicional", "→", "bleiben gleich"],
        ])
        + h2("Aufforderungen: que + Subjuntivo")
        + examples([
            ("„¡Llámame!“ → Me dice que lo " + hl("llame") + ".", "Er sagt, ich soll ihn anrufen."),
            ("„¡Llámame!“ → Me dijo que lo " + hl("llamara") + ".", "Er sagte, ich solle ihn anrufen."),
        ])
        + box("warn", "decir hat zwei Bedeutungen",
              "<i>decir que</i> + Indikativ = <b>mitteilen</b>: <i>Me dijo que <b>había comprado</b> pan.</i><br>"
              "<i>decir que</i> + Subjuntivo = <b>auffordern</b>: <i>Me dijo que <b>comprara</b> pan.</i>")
        + h2("Fragen")
        + table(["Frage", "Indirekt"], [
            ["Ja/Nein: „¿Tienes tiempo?“", "Me preguntó " + hl("si") + " tenía tiempo."],
            ["W-Frage: „¿Dónde vives?“", "Me preguntó " + hl("dónde") + " vivía. <i>(Akzent bleibt!)</i>"],
        ])
        + h2("Orts- und Zeitangaben")
        + table(["Direkt", "Indirekt (später, woanders)"], [
            ["hoy · ahora", "aquel día · entonces"],
            ["mañana", "al día siguiente"],
            ["ayer", "el día anterior"],
            ["aquí · este", "allí · ese / aquel"],
            ["venir · traer", "ir · llevar"],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Das Deutsche nimmt für die indirekte Rede den <b>Konjunktiv I</b> (<i>er sei müde</i>). "
              "Spanisch hat dafür keinen eigenen Modus – es nimmt den normalen Indikativ, nur verschoben: "
              "<i>Dijo que <b>estaba</b> cansado.</i>")
    ),
    exercises=[
        M("„Estoy cansado.“ → Dice que ___ cansado.", ["está", "estaba", "estuviera"], "está",
          "Einleitung im Präsens (dice que) → keine Zeitverschiebung.", "Er sagt, dass er müde ist."),
        M("„Estoy cansado.“ → Dijo que ___ cansado.", ["está", "estaba", "estuvo"], "estaba",
          "Einleitung in der Vergangenheit: Präsens → <b>Imperfecto</b>.", "Er sagte, er sei müde."),
        G("„Vendré mañana.“ → Me dijo que ___ al día siguiente. (venir)", "vendría",
          "Futuro → <b>Condicional</b>; <i>mañana</i> → <i>al día siguiente</i>.",
          "Er sagte mir, er werde am nächsten Tag kommen."),
        G("„He perdido las llaves.“ → Dijo que ___ las llaves. (perder)", "había perdido",
          "Perfecto → <b>Pluscuamperfecto</b>.", "Sie sagte, sie habe die Schlüssel verloren."),
        G("„Fui al médico.“ → Me contó que ___ al médico. (ir)", ["había ido", "fue"],
          "Indefinido → Pluscuamperfecto: <b>había ido</b> (<i>fue</i> bleibt oft auch stehen).",
          "Er erzählte mir, er sei beim Arzt gewesen."),
        G("„Vivía en Roma.“ → Dijo que ___ en Roma. (vivir)", "vivía",
          "Imperfecto bleibt unverändert.", "Sie sagte, sie habe in Rom gewohnt."),
        G("„Me gustaría ir.“ → Dijo que le ___ ir. (gustar)", "gustaría",
          "Condicional bleibt unverändert.", "Er sagte, er würde gern hingehen."),
        G("„Estoy trabajando.“ → Dijo que ___ trabajando. (estar)", "estaba",
          "Präsens → Imperfecto: <b>estaba</b> trabajando.", "Er sagte, er arbeite gerade."),
        G("„Ya habíamos comido.“ → Dijeron que ya ___ comido. (haber)", "habían",
          "Pluscuamperfecto bleibt: <b>habían</b> comido.", "Sie sagten, sie hätten schon gegessen."),
        G("„Saldremos a las ocho.“ → Dijeron que ___ a las ocho. (salir)", "saldrían",
          "Futuro → Condicional: <b>saldrían</b>.", "Sie sagten, sie würden um acht losgehen."),
        G("„Nunca he estado en Cuba.“ → Me dijo que nunca ___ en Cuba. (estar)", "había estado",
          "Perfecto → <b>había estado</b>.", "Er sagte mir, er sei nie in Kuba gewesen."),
        M("„Tengo que irme.“ → Dijo que ___ que irse.", ["tenía", "tuvo", "tendría"], "tenía",
          "Präsens → Imperfecto.", "Er sagte, er müsse gehen."),
        G("„Hoy no puedo.“ → Dijo que aquel día no ___. (poder)", "podía",
          "Präsens → Imperfecto; <i>hoy</i> → <i>aquel día</i>.", "Er sagte, an jenem Tag könne er nicht."),
        M("„¡Llámame!“ → Me dice que lo ___.", ["llame", "llamo", "llamara"], "llame",
          "Aufforderung → que + Subjuntivo; Einleitung im Präsens → <b>presente</b>.",
          "Er sagt, ich soll ihn anrufen."),
        G("„¡Llámame!“ → Me dijo que lo ___. (llamar)", RA("llamara"),
          "Aufforderung, Einleitung in der Vergangenheit → <b>Subj. imperfecto</b>.",
          "Er sagte mir, ich solle ihn anrufen."),
        G("„¡No toquéis nada!“ → Nos dijo que no ___ nada. (tocar)", RA("tocáramos"),
          "Verneinte Aufforderung → que no + <b>tocáramos</b>.", "Er sagte uns, wir sollten nichts anfassen."),
        G("„Espero que te guste.“ → Dijo que esperaba que me ___. (gustar)", RA("gustara"),
          "Subj. presente → <b>Subj. imperfecto</b>.", "Sie sagte, sie hoffe, dass es mir gefalle."),
        M("Mi madre me pidió que ___ el pan.", ["comprara", "compraba", "compraría"], "comprara",
          "<i>pedir que</i> (bitten) → immer Subjuntivo.", "Meine Mutter bat mich, das Brot zu kaufen."),
        M("Mi madre me dijo que ___ el pan. (Info: Sie hat es schon gekauft.)", ["había comprado", "comprara"],
          "había comprado", "<i>decir</i> als Mitteilung → Indikativ.", "Meine Mutter sagte mir, sie habe das Brot gekauft."),
        M("Mi madre me dijo que ___ el pan. (Auftrag: Ich soll es kaufen.)", ["había comprado", "comprara"],
          "comprara", "<i>decir</i> als Aufforderung → Subjuntivo.", "Meine Mutter sagte mir, ich solle das Brot kaufen."),
        M("„¿Tienes tiempo?“ → Me preguntó ___ tiempo.", ["si tenía", "que tenía", "qué tenía"], "si tenía",
          "Ja/Nein-Frage → <b>si</b> (ob) + Zeitverschiebung.", "Er fragte mich, ob ich Zeit habe."),
        M("„¿Dónde vives?“ → Me preguntó ___.", ["dónde vivía", "si dónde vivía", "que dónde vives"],
          "dónde vivía", "W-Frage → Fragewort bleibt (mit Akzent) + Zeitverschiebung.",
          "Sie fragte mich, wo ich wohne."),
        G("„¿Cuándo vas a volver?“ → Me preguntó cuándo ___ a volver. (ir)", "iba",
          "ir a + Infinitiv: <i>vas a</i> → <b>iba a</b>.", "Er fragte mich, wann ich zurückkommen würde."),
        M("„¿Puedes ayudarme?“ → Me preguntó si ___ ayudarle.", ["podía", "puedo", "pudo"], "podía",
          "Präsens → Imperfecto.", "Er fragte mich, ob ich ihm helfen könne."),
        M("„Mañana“ wird in der indirekten Rede (Vergangenheit) zu …",
          ["al día siguiente", "mañana", "el día anterior"], "al día siguiente",
          "<i>mañana</i> → <b>al día siguiente</b>.", "am nächsten Tag"),
        M("„Ayer“ wird in der indirekten Rede zu …", ["el día anterior", "al día siguiente", "aquel día"],
          "el día anterior", "<i>ayer</i> → <b>el día anterior</b>.", "am Vortag"),
        M("„Este libro es mío.“ → Dijo que ___ libro era suyo.", ["aquel", "este"], "aquel",
          "Demonstrativa verschieben sich: <i>este</i> → <b>ese / aquel</b>; <i>mío</i> → <b>suyo</b>.",
          "Er sagte, jenes Buch gehöre ihm."),
        M("Er sagte, er sei krank.", ["Dijo que estaba enfermo.", "Dijo que esté enfermo.", "Dijo que sea enfermo."],
          "Dijo que estaba enfermo.",
          "Deutscher Konjunktiv I (<i>sei</i>) → im Spanischen einfach <b>Imperfecto</b>, kein Subjuntivo.",
          "enfermo = krank"),
        M("Sie fragte, ob wir mitkommen wollten.",
          ["Preguntó si queríamos venir.", "Preguntó que queríamos venir.", "Preguntó si queramos venir."],
          "Preguntó si queríamos venir.", "Ja/Nein-Frage → <b>si</b> + Imperfecto.", "querer = wollen"),
    ],
))

# ==========================================================================
# 6. Passiv & se
# ==========================================================================

B2_TOPICS.append(dict(
    id="passiv_se", level="B2", icon="🏗️",
    title="Passiv & unpersönliches se",
    subtitle="fue construido · se venden pisos · se me olvidó",
    html=(
        p("Das deutsche <i>werden</i>-Passiv ist allgegenwärtig. Im Spanischen gibt es dafür mehrere Wege – "
          "und der häufigste ist nicht das Passiv mit <i>ser</i>, sondern <b>se</b>.")
        + h2("1 · Vorgangspassiv: ser + Partizip")
        + p("Vor allem in Nachrichten, Geschichte und Texten. Das Partizip richtet sich nach dem Subjekt, "
            "der Täter wird mit <b>por</b> angeschlossen.")
        + examples([
            ("La catedral " + hl("fue construida") + " en el siglo XIII.", "Die Kathedrale wurde im 13. Jh. gebaut."),
            ("Los ladrones " + hl("fueron detenidos") + " por la policía.", "Die Diebe wurden von der Polizei festgenommen."),
        ])
        + h2("2 · Zustandspassiv: estar + Partizip")
        + p("Beschreibt das <b>Ergebnis</b>: <i>La tienda " + hl("está cerrada") + ".</i> (Der Laden ist geschlossen.) "
            "Vergleiche: <i>La tienda " + hl("fue cerrada") + " por la policía.</i> (wurde geschlossen – Vorgang).")
        + h2("3 · Passiv mit se (pasiva refleja) – im Alltag die Nummer 1")
        + p("<b>se</b> + Verb in der 3. Person. Das Verb richtet sich nach der Sache:")
        + examples([
            ("Se " + hl("vende") + " piso.", "Wohnung zu verkaufen."),
            ("Se " + hl("venden") + " pisos.", "Wohnungen zu verkaufen."),
            ("Aquí se " + hl("habla") + " alemán.", "Hier wird Deutsch gesprochen."),
        ])
        + h2("4 · Unpersönliches se = „man“")
        + p("Ohne Subjekt steht das Verb im <b>Singular</b>: <i>Aquí se " + hl("vive") + " bien.</i> (Hier lebt man gut.) "
            "Bei Personen mit <b>a</b> ebenfalls Singular: <i>Se " + hl("busca") + " a los responsables.</i>")
        + h2("5 · Ungewollte Missgeschicke: se + me/te/le …")
        + p("Wenn etwas „einfach passiert“, wird die Sache zum Subjekt, der Betroffene steht als Pronomen:")
        + table(["Spanisch", "wörtlich", "Deutsch"], [
            ["Se " + hl("me") + " olvidó la llave.", "Mir ist der Schlüssel vergessen gegangen.", "Ich habe den Schlüssel vergessen."],
            ["Se " + hl("le") + " rompieron las gafas.", "Ihm sind die Brillen zerbrochen.", "Seine Brille ist kaputtgegangen."],
            ["Se " + hl("nos") + " acabó la leche.", "Uns ist die Milch ausgegangen.", "Wir haben keine Milch mehr."],
        ])
        + box("de", "Deutsch vs. Spanisch: „man“",
              "„man“ hat drei Entsprechungen: <b>se</b> (<i>se dice que …</i>), die <b>3. Person Plural</b> "
              "(<i>dicen que …</i>) und <b>uno</b>, wenn man sich selbst einschließt (<i>uno nunca sabe</i>).")
        + box("warn", "Nicht zu viel ser-Passiv",
              "<i>Aquí alemán es hablado</i> ist grammatisch möglich, klingt aber völlig unnatürlich. "
              "Im Alltag: <b>se</b> oder ein aktiver Satz.")
    ),
    exercises=[
        G("La catedral ___ construida en el siglo XIII. (ser, Indefinido)", "fue",
          "Vorgangspassiv: <b>ser</b> + Partizip; abgeschlossener Vorgang → <b>fue</b>.",
          "Die Kathedrale wurde im 13. Jahrhundert gebaut."),
        G("Los ladrones fueron ___ por la policía. (detener)", "detenidos",
          "Das Partizip passt sich an: <b>detenidos</b> (männlich Plural).",
          "Die Diebe wurden von der Polizei festgenommen."),
        G("El Quijote fue ___ por Cervantes. (escribir)", "escrito",
          "<i>escribir</i> → <b>escrito</b> (unregelmäßig).", "Der Quijote wurde von Cervantes geschrieben."),
        G("La ley fue ___ por el Parlamento. (aprobar)", "aprobada",
          "Partizip nach <i>la ley</i> → <b>aprobada</b>.", "Das Gesetz wurde vom Parlament verabschiedet."),
        M("Las cartas fueron ___ ayer.", ["enviadas", "enviados", "enviado"], "enviadas",
          "Partizip richtet sich nach <i>las cartas</i> (weiblich Plural).", "Die Briefe wurden gestern verschickt."),
        M("La tienda ___ cerrada. (Man sieht: Sie ist zu.)", ["está", "es"], "está",
          "Zustand, Ergebnis → <b>estar</b> + Partizip.", "Der Laden ist geschlossen."),
        M("La tienda ___ cerrada por la policía ayer. (Vorgang)", ["fue", "estuvo"], "fue",
          "Vorgang mit Täter und Zeitpunkt → <b>ser</b> + Partizip.", "Der Laden wurde gestern von der Polizei geschlossen."),
        M("Todo ___ preparado para la fiesta.", ["está", "es"], "está",
          "Ergebnis/Zustand → <b>estar</b>.", "Alles ist für die Party vorbereitet."),
        G("Las ventanas ___ abiertas cuando llegué. (estar)", "estaban",
          "Zustand → estar; Hintergrund in der Vergangenheit → <b>estaban</b>.", "Die Fenster waren offen, als ich ankam."),
        M("Aquí ___ pisos.", ["se vende", "se venden"], "se venden",
          "Passiv mit <b>se</b>: Das Verb richtet sich nach der Sache (pisos → Plural).",
          "Hier werden Wohnungen verkauft."),
        M("En este restaurante ___ muy bien.", ["se come", "se comen"], "se come",
          "Unpersönliches <b>se</b> ohne Subjekt → Singular (= man isst).", "In diesem Restaurant isst man sehr gut."),
        G("En Brasil ___ portugués. (hablar)", "se habla",
          "Passiv mit se, eine Sprache → <b>se habla</b>.", "In Brasilien spricht man Portugiesisch."),
        G("¿Cómo ___ esta palabra? (escribir)", "se escribe",
          "<b>se escribe</b> = schreibt man.", "Wie schreibt man dieses Wort?"),
        G("___ camareros para el verano. (buscar)", "Se buscan",
          "Personen <b>ohne</b> <i>a</i> (unbestimmt) → wie Sachen: Plural <b>se buscan</b>.",
          "Kellner für den Sommer gesucht."),
        M("___ a los responsables del accidente.", ["Se busca", "Se buscan"], "Se busca",
          "Bestimmte Personen mit <b>a</b> → unpersönlich, immer Singular.",
          "Die Verantwortlichen des Unfalls werden gesucht."),
        G("En España ___ muy tarde. (cenar)", "se cena",
          "Unpersönlich → <b>se cena</b>.", "In Spanien isst man sehr spät zu Abend."),
        G("Desde aquí ___ las montañas. (ver)", "se ven",
          "Sache im Plural → <b>se ven</b>.", "Von hier sieht man die Berge."),
        G("Antes ___ más cartas que ahora. (escribir, Imperfecto)", "se escribían",
          "Früher (Gewohnheit) → Imperfecto, Plural nach <i>cartas</i>: <b>se escribían</b>.",
          "Früher wurden mehr Briefe geschrieben als heute."),
        M("Hier wird Deutsch gesprochen. (natürlichste Form)",
          ["Aquí se habla alemán.", "Aquí alemán es hablado.", "Aquí es hablado alemán."],
          "Aquí se habla alemán.", "Das ser-Passiv klingt im Alltag steif – Spanisch nimmt <b>se</b>.",
          "hablar = sprechen"),
        M("Die Brücke wird gerade gebaut.",
          ["Se está construyendo el puente.", "El puente se está construido.", "El puente está construyendo."],
          "Se está construyendo el puente.", "Laufender Vorgang → <b>se está</b> + Gerundium.",
          "construir = bauen · el puente = die Brücke"),
        M("„Se alquila“ auf einem Schild bedeutet …", ["zu vermieten", "zu verkaufen", "vermietet"],
          "zu vermieten", "<i>alquilar</i> = vermieten → <b>se alquila</b> = zu vermieten.", "alquilar = (ver)mieten"),
        M("Man weiß nie.", ["Nunca se sabe.", "Nunca se saben.", "Nunca sabe."], "Nunca se sabe.",
          "Unpersönliches <b>se</b> → Singular.", "saber = wissen"),
        M("Man sagt, dass er sehr reich ist.",
          ["Dicen que es muy rico.", "Se dicen que es muy rico.", "Dice que es muy rico."],
          "Dicen que es muy rico.",
          "„man“ = <b>3. Person Plural</b> ohne Subjekt (auch <i>se dice que</i> – aber nie <i>se dicen</i>). "
          "<i>Dice</i> hieße „er sagt“.", "decir = sagen · rico = reich"),
        G("___ las llaves en casa. (olvidar, a mí, Indefinido)", "Se me olvidaron",
          "Ungewolltes Missgeschick: <b>se + me</b> + Verb nach der Sache (las llaves → Plural).",
          "Ich habe die Schlüssel zu Hause vergessen."),
        M("Mir ist das Glas runtergefallen.", ["Se me cayó el vaso.", "Me caí el vaso.", "Se me caí el vaso."],
          "Se me cayó el vaso.", "Missgeschick: se + me + Verb in der 3. Person (nach <i>el vaso</i>).",
          "caerse = fallen · el vaso = das Glas"),
        M("___ la leche. Hay que comprar más.", ["Se nos ha acabado", "Nos hemos acabado", "Se hemos acabado"],
          "Se nos ha acabado", "se + <b>nos</b> + Verb in der 3. Person (nach <i>la leche</i>).",
          "Uns ist die Milch ausgegangen. Wir müssen mehr kaufen."),
        G("A Pedro ___ las gafas. (romper, Indefinido)", "se le rompieron",
          "Betroffener <i>a Pedro</i> → <b>le</b>; Verb nach <i>las gafas</i> (Plural): <b>se le rompieron</b>.",
          "Pedros Brille ist kaputtgegangen."),
        M("¿___ el móvil otra vez?", ["Se te ha perdido", "Te has perdido", "Se has perdido"], "Se te ha perdido",
          "Missgeschick → se + <b>te</b> + 3. Person. (<i>te has perdido</i> = du hast dich verlaufen.)",
          "Hast du schon wieder dein Handy verloren?"),
    ],
))

# ==========================================================================
# 7. „werden“ auf Spanisch
# ==========================================================================

B2_TOPICS.append(dict(
    id="verbos_cambio", level="B2", icon="🦋",
    title="„Werden“ auf Spanisch",
    subtitle="ponerse, volverse, hacerse, quedarse, convertirse en",
    html=(
        p("Für das deutsche <b>werden</b> gibt es im Spanischen kein einzelnes Verb. Welches du brauchst, hängt "
          "davon ab, <b>wie</b> sich etwas verändert: plötzlich oder dauerhaft, gewollt oder ungewollt.")
        + table(["Verb", "Art der Veränderung", "Beispiele"], [
            ["<b>ponerse</b> + Adj.", "plötzlich, vorübergehend: Gefühl, Aussehen, Gesundheit",
             "ponerse " + hl("rojo, nervioso, triste, enfermo, contento")],
            ["<b>volverse</b> + Adj.", "tiefgreifend, meist ungewollt: Charakter",
             "volverse " + hl("loco, egoísta, desconfiado, más tranquilo")],
            ["<b>hacerse</b> + Adj./Subst.", "durch eigenes Zutun, schrittweise: Beruf, Religion, Status",
             "hacerse " + hl("rico, médico, famoso, vegetariano, amigos")],
            ["<b>convertirse en</b> + Subst.", "Verwandlung in etwas anderes",
             "convertirse en " + hl("una estrella, un problema")],
            ["<b>quedarse</b> + Adj.", "Ergebnis eines Ereignisses, oft ein Verlust",
             "quedarse " + hl("ciego, sordo, solo, embarazada, sin trabajo")],
            ["<b>llegar a ser</b> + Subst.", "Ziel nach langem Weg", "llegar a ser " + hl("presidente")],
        ])
        + examples([
            ("Cuando la vi, " + hl("me puse") + " rojo.", "Als ich sie sah, wurde ich rot."),
            ("Con los años " + hl("se ha vuelto") + " muy desconfiado.", "Mit den Jahren ist er sehr misstrauisch geworden."),
            ("Trabajó mucho y " + hl("se hizo") + " rico.", "Er arbeitete viel und wurde reich."),
            ("Tras el accidente " + hl("se quedó") + " ciego.", "Nach dem Unfall wurde er blind."),
        ])
        + h2("Feste Wendungen")
        + table(["Deutsch", "Spanisch"], [
            ["Es wird spät / dunkel.", hl("Se hace") + " tarde / de noche."],
            ["Ich werde 30.", hl("Cumplo") + " 30 años."],
            ["Es wird kalt.", hl("Empieza a hacer") + " frío. / Hace cada vez más frío."],
            ["Er fing an zu weinen.", hl("Se puso a") + " llorar."],
        ])
        + box("de", "Nicht jedes „werden“ ist eine Veränderung",
              "<b>Futur:</b> <i>Ich werde gehen</i> → <i>voy a ir / iré</i>.<br>"
              "<b>Passiv:</b> <i>Das Haus wird gebaut</i> → <i>se construye la casa</i>.<br>"
              "<b>Vermutung:</b> <i>Er wird wohl zu Hause sein</i> → <i>estará en casa</i>.")
        + box("tip", "Eselsbrücke",
              "<b>ponerse</b> = Gesicht (man sieht es sofort) · <b>volverse</b> = Wesen · "
              "<b>hacerse</b> = selbst gemacht · <b>quedarse</b> = übrig bleiben")
    ),
    exercises=[
        M("Cuando la vi, ___ rojo.", ["me puse", "me volví", "me hice"], "me puse",
          "Plötzliche, vorübergehende Veränderung (Farbe, Gefühl) → <b>ponerse</b>.", "Als ich sie sah, wurde ich rot."),
        M("Con los años ___ más tranquilo.", ["se ha vuelto", "se ha puesto", "se ha quedado"], "se ha vuelto",
          "Tiefe, dauerhafte Charakterveränderung → <b>volverse</b>.", "Mit den Jahren ist er ruhiger geworden."),
        M("Trabajó mucho y ___ rico.", ["se hizo", "se puso", "se quedó"], "se hizo",
          "Durch eigene Anstrengung erreicht → <b>hacerse</b>.", "Er arbeitete viel und wurde reich."),
        M("Después del accidente ___ ciego.", ["se quedó", "se puso", "se hizo"], "se quedó",
          "Ergebnis eines Ereignisses, Verlust → <b>quedarse</b>.", "Nach dem Unfall wurde er blind."),
        M("La oruga ___ una mariposa.", ["se convirtió en", "se puso", "se hizo"], "se convirtió en",
          "Verwandlung in etwas anderes (+ Substantiv) → <b>convertirse en</b>.",
          "Die Raupe wurde zu einem Schmetterling."),
        M("Después de muchos años, ___ director de la empresa.", ["llegó a ser", "se puso", "se quedó"], "llegó a ser",
          "Ziel nach langem Weg → <b>llegar a ser</b>.", "Nach vielen Jahren wurde er Direktor der Firma."),
        G("Mi hermana ___ muy nerviosa antes del examen. (ponerse, Indefinido)", "se puso",
          "Vorübergehendes Gefühl → <b>se puso</b>.", "Meine Schwester wurde vor der Prüfung sehr nervös."),
        G("Mi abuelo ___ muy contento cuando lo visitamos. (ponerse, Präsens)", "se pone",
          "Spontane Gefühlsreaktion → <b>se pone</b>.", "Mein Opa freut sich sehr, wenn wir ihn besuchen."),
        G("Al ver la nota, ___ pálido. (ponerse, él)", "se puso",
          "Aussehen ändert sich plötzlich → <b>se puso</b>.", "Als er die Note sah, wurde er blass."),
        G("Mi primo ___ vegetariano el año pasado. (hacerse)", "se hizo",
          "Bewusste Entscheidung (Ernährung, Religion, Ideologie) → <b>hacerse</b>.",
          "Mein Cousin ist letztes Jahr Vegetarier geworden."),
        G("Si sigo así, me voy a ___ loco. (volver)", "volver",
          "<b>volverse loco</b> = verrückt werden (Pronomen steht schon vorne: me voy a volver).",
          "Wenn ich so weitermache, werde ich verrückt."),
        G("Cuando oyó la noticia, ___ sin palabras. (quedarse, él)", "se quedó",
          "Zustand als Folge eines Ereignisses → <b>se quedó</b>.", "Als er die Nachricht hörte, war er sprachlos."),
        G("Después del divorcio, ___ sola en una casa enorme. (quedarse, ella)", "se quedó",
          "Ergebnis, Zurückbleiben → <b>se quedó</b>.", "Nach der Scheidung blieb sie allein in einem riesigen Haus zurück."),
        M("Desde que es famoso, ___ muy arrogante.", ["se ha vuelto", "se ha puesto", "se ha hecho"], "se ha vuelto",
          "Charakterveränderung → <b>volverse</b>.", "Seit er berühmt ist, ist er sehr arrogant geworden."),
        M("Das Kind wurde krank.", ["El niño se puso enfermo.", "El niño se hizo enfermo.",
                                    "El niño se convirtió en enfermo."],
          "El niño se puso enfermo.", "Gesundheit, vorübergehend → <b>ponerse</b> enfermo.", "enfermo = krank"),
        M("Sie wurde schwanger.", ["Se quedó embarazada.", "Se puso embarazada.", "Se hizo embarazada."],
          "Se quedó embarazada.", "Feste Wendung: <b>quedarse embarazada</b>.", "embarazada = schwanger"),
        M("Wir sind Freunde geworden.", ["Nos hicimos amigos.", "Nos pusimos amigos.", "Nos volvimos en amigos."],
          "Nos hicimos amigos.", "Beziehung, die sich entwickelt → <b>hacerse</b> amigos.", "amigo = Freund"),
        M("Er wurde Arzt.", ["Se hizo médico.", "Se puso médico.", "Se quedó médico."], "Se hizo médico.",
          "Beruf durch Ausbildung → <b>hacerse</b> (auch: <i>llegó a ser médico</i>).", "médico = Arzt"),
        M("Die Stadt ist zu einem Touristenziel geworden.",
          ["La ciudad se ha convertido en un destino turístico.", "La ciudad se ha puesto un destino turístico.",
           "La ciudad se ha quedado un destino turístico."],
          "La ciudad se ha convertido en un destino turístico.",
          "Verwandlung + Substantiv → <b>convertirse en</b>.", "el destino = das Ziel"),
        M("Es wird spät.", ["Se hace tarde.", "Se pone tarde.", "Se vuelve tarde."], "Se hace tarde.",
          "Feste Wendung: <b>hacerse tarde / de noche</b>.", "tarde = spät"),
        M("Ich werde morgen 30.", ["Mañana cumplo 30 años.", "Mañana me hago 30 años.", "Mañana me pongo 30 años."],
          "Mañana cumplo 30 años.", "Alter: <b>cumplir</b> … años.", "cumplir = (ein Alter) erreichen"),
        M("Es wird kalt.", ["Empieza a hacer frío.", "Se pone frío.", "Se vuelve frío."], "Empieza a hacer frío.",
          "Wetter: <b>empezar a hacer</b> frío / calor.", "frío = Kälte"),
        M("Plötzlich fing es an zu regnen.",
          ["De repente se puso a llover.", "De repente se hizo llover.", "De repente se volvió a llover."],
          "De repente se puso a llover.", "<b>ponerse a</b> + Infinitiv = (plötzlich) anfangen zu.",
          "llover = regnen"),
        M("Ich werde morgen nach Madrid fahren. (Futur!)",
          ["Mañana voy a ir a Madrid.", "Mañana me pongo a ir a Madrid.", "Mañana me hago ir a Madrid."],
          "Mañana voy a ir a Madrid.", "„werden“ als Futur → <b>ir a</b> + Infinitiv (oder Futuro) – kein Verb des Werdens.",
          "ir = fahren, gehen"),
        M("Das Haus wird renoviert. (Passiv!)",
          ["Se está renovando la casa.", "La casa se pone renovada.", "La casa se vuelve renovada."],
          "Se está renovando la casa.", "„werden“ als Passiv → <b>se</b> (oder ser + Partizip).",
          "renovar = renovieren"),
    ],
))
