RAW = """
## subj_perfecto
G | Me alegro de que ___. (venir, tú) | hayas venido | Gefühl über etwas Geschehenes → <b>hayas venido</b>. | Ich freue mich, dass du gekommen bist.
G | No creo que lo ___ él. (hacer) | haya hecho | Zweifel an etwas Geschehenem → <b>haya hecho</b>. | Ich glaube nicht, dass er es getan hat.
G | Espero que ___ bien. (llegar, vosotros) | hayáis llegado | Hoffnung über Unbekanntes → <b>hayáis llegado</b>. | Ich hoffe, ihr seid gut angekommen.
G | Ojalá ___ el examen. (aprobar, ella) | haya aprobado | ojalá + unbekannter Ausgang → <b>haya aprobado</b>. | Hoffentlich hat sie die Prüfung bestanden.
G | Cuando ___, llámame. (terminar, tú) | hayas terminado | Zukunft, dann abgeschlossen → <b>hayas terminado</b>. | Wenn du fertig bist, ruf mich an.
G | Es raro que no ___ todavía. (llamar, ellos) | hayan llamado | Bewertung + Geschehen (bzw. Nichtgeschehen) → <b>hayan llamado</b>. | Es ist seltsam, dass sie noch nicht angerufen haben.
G | Siento que ___ tanto tiempo. (esperar, tú) | hayas esperado | Gefühl → <b>hayas esperado</b>. | Es tut mir leid, dass du so lange gewartet hast.
G | No es posible que ya ___ todo. (comer, ellos) | hayan comido | Unmöglichkeit → <b>hayan comido</b>. | Es ist nicht möglich, dass sie schon alles gegessen haben.
G | Dudo que ___ la verdad. (decir, él) | haya dicho | decir → <b>dicho</b>. | Ich bezweifle, dass er die Wahrheit gesagt hat.
G | Me sorprende que no ___ nada. (ver, tú) | hayas visto | ver → <b>visto</b>. | Es überrascht mich, dass du nichts gesehen hast.
G | Es una pena que ___ el concierto. (cancelar, ellos) | hayan cancelado | Bewertung → <b>hayan cancelado</b>. | Es ist schade, dass sie das Konzert abgesagt haben.
G | No conozco a nadie que ___ en Japón. (estar) | haya estado | Nicht existierende Person + Erfahrung → <b>haya estado</b>. | Ich kenne niemanden, der schon in Japan war.
G | Busco a alguien que ___ este libro. (leer) | haya leído | Gesuchte Person + Erfahrung → <b>haya leído</b>. | Ich suche jemanden, der dieses Buch gelesen hat.
G | Avísame en cuanto ___. (salir, tú) | hayas salido | Zukunft, abgeschlossen → <b>hayas salido</b>. | Sag mir Bescheid, sobald du losgegangen bist.
G | Espero que ___ (vosotros) bien. (dormir) | hayáis dormido | <b>hayáis dormido</b>. | Ich hoffe, ihr habt gut geschlafen.
G | Me alegra que te ___ el regalo. (gustar) | haya gustado | gustar → Singular: <b>haya gustado</b>. | Mich freut, dass dir das Geschenk gefallen hat.
G | Me alegra que te ___ las flores. (gustar) | hayan gustado | Plural (las flores) → <b>hayan gustado</b>. | Mich freut, dass dir die Blumen gefallen haben.
G | No creo que ___ (ellos) la carta. (escribir) | hayan escrito | escribir → <b>escrito</b>. | Ich glaube nicht, dass sie den Brief geschrieben haben.
G | Puede que ya ___. (irse, él) | se haya ido | Reflexiv: Pronomen vor <i>haya</i> → <b>se haya ido</b>. | Vielleicht ist er schon gegangen.
G | Es normal que ___ nervioso. (ponerse, tú) | te hayas puesto | <b>te hayas puesto</b> (poner → puesto). | Es ist normal, dass du nervös geworden bist.
G | Ojalá no ___ nada grave. (pasar) | haya pasado | <b>haya pasado</b>. | Hoffentlich ist nichts Schlimmes passiert.
G | Cuando ___ los deberes, podéis salir. (hacer, vosotros) | hayáis hecho | <b>hayáis hecho</b>. | Wenn ihr die Hausaufgaben gemacht habt, dürft ihr raus.
G | No pienso que ___ (nosotros) un error. (cometer) | hayamos cometido | <b>hayamos cometido</b>. | Ich glaube nicht, dass wir einen Fehler gemacht haben.
G | Qué bien que ___ (vosotros) a tiempo. (llegar) | hayáis llegado | <i>qué bien que</i> → Subjuntivo: <b>hayáis llegado</b>. | Wie schön, dass ihr rechtzeitig angekommen seid.
M | Me alegro de que ___. (Er ist gestern gekommen.) | *haya venido ; venga ; viniera | Geschehen + Auslöser im Präsens → Subj. perfecto. | Ich freue mich, dass er gekommen ist.
M | Me alegro de que ___ mañana. | *venga ; haya venido ; viniera | Zukunft → Subj. <b>presente</b>. | Ich freue mich, dass er morgen kommt.
M | Me alegré de que ___. | *viniera ; haya venido ; venga | Auslöser in der Vergangenheit → Subj. <b>imperfecto</b>. | Ich freute mich, dass er kam.
M | No creo que ___ ayer. | *haya llovido ; llueva ; ha llovido | Zweifel an etwas Vergangenem → <b>haya llovido</b>. | Ich glaube nicht, dass es gestern geregnet hat.
M | Creo que ___ ayer. | *ha llovido ; haya llovido | Überzeugung → Indikativ (Perfecto). | Ich glaube, dass es gestern geregnet hat.
M | Sé que ___ (tú) mucho. | *has trabajado ; hayas trabajado | Wissen → Indikativ. | Ich weiß, dass du viel gearbeitet hast.
M | Es bueno que ___ (tú) mucho. | *hayas trabajado ; has trabajado | Bewertung → Subj. perfecto. | Es ist gut, dass du viel gearbeitet hast.
M | Cuando ___, nos vamos. | *hayáis comido ; habéis comido ; comeréis | cuando + Zukunft (abgeschlossen) → Subj. perfecto. | Wenn ihr gegessen habt, gehen wir.
M | Ich hoffe, dass du gut geschlafen hast. | *Espero que hayas dormido bien. ; Espero que has dormido bien. ; Espero que durmieras bien. | Hoffnung (Präsens) + Vergangenes → Subj. perfecto. | dormir = schlafen
M | Es tut mir leid, dass ich dich gestört habe. | *Siento haberte molestado. ; Siento que te haya molestado. ; Siento que te he molestado. | Gleiches Subjekt (ich – ich) → Infinitiv: <b>siento haberte molestado</b>. Mit <i>que</i> + Subjuntivo wäre es jemand anderes. | molestar = stören
M | Ich glaube nicht, dass sie es gewusst hat. | *No creo que lo haya sabido. ; No creo que lo ha sabido. ; No creo que lo sepa. | Zweifel + Vergangenes → <b>haya sabido</b>. | saber = wissen
M | Sobald du angekommen bist, schreib mir. | *En cuanto hayas llegado, escríbeme. ; En cuanto has llegado, escríbeme. ; En cuanto llegarás, escríbeme. | Zukunft, abgeschlossen → Subj. perfecto. | llegar = ankommen
M | Welche Form ist richtig? (haber, nosotros) | *hayamos ; hayemos ; habamos | haber → <b>hayamos</b>. | haber = haben (Hilfsverb)
M | Welche Form ist richtig? (abrir, él) | *haya abierto ; haya abrido ; halla abierto | abrir → <b>abierto</b>; <i>halla</i> = er findet. | abrir = öffnen
M | Welche Form ist richtig? (volver, tú) | *hayas vuelto ; hayas volvido ; has vuelto que | volver → <b>vuelto</b>. | volver = zurückkommen
M | Welche Form ist richtig? (romper, ellos) | *hayan roto ; hayan rompido ; han roto que | romper → <b>roto</b>. | romper = kaputt machen
M | Welche Form ist richtig? (poner, vosotros) | *hayáis puesto ; hayáis ponido ; habéis puesto que | poner → <b>puesto</b>. | poner = stellen
M | No es que no ___ (yo), es que no he podido. | *haya querido ; he querido ; quisiera | <b>no es que</b> + Vergangenes → Subj. perfecto. | Es ist nicht so, dass ich nicht gewollt hätte – ich konnte nicht.
M | Es posible que ___ el tren. | *hayan perdido ; han perdido ; perdieron | Möglichkeit + Vergangenes → Subj. perfecto. | Es ist möglich, dass sie den Zug verpasst haben.
M | Es seguro que ___ el tren. | *han perdido ; hayan perdido | Gewissheit → Indikativ. | Es ist sicher, dass sie den Zug verpasst haben.
M | El que ___ terminado puede salir. | *haya ; ha ; hubo | Unbestimmt „wer auch immer“ → <b>haya</b>. | Wer fertig ist, darf hinausgehen.
M | Te lo explicaré cuando ___ el capítulo. | *hayas leído ; has leído ; leerás | Zukunft, abgeschlossen → Subj. perfecto. | Ich erkläre es dir, wenn du das Kapitel gelesen hast.
G | Ojalá ___ (ellos) la llave. (encontrar) | hayan encontrado | <b>hayan encontrado</b>. | Hoffentlich haben sie den Schlüssel gefunden.
G | No me parece que ___ bien. (salir, el examen) | haya salido | <b>haya salido</b>. | Ich habe nicht den Eindruck, dass die Prüfung gut gelaufen ist.
G | Me extraña que no te ___ nadie. (avisar) | haya avisado | <i>me extraña que</i> → <b>haya avisado</b>. | Es wundert mich, dass dir niemand Bescheid gesagt hat.
G | Lamento que ___ (vosotros) problemas. (tener) | hayáis tenido | <b>hayáis tenido</b>. | Ich bedaure, dass ihr Probleme hattet.
G | Me molesta que no me lo ___. (decir, tú) | hayas dicho | <b>hayas dicho</b>. | Es ärgert mich, dass du es mir nicht gesagt hast.
G | Es mejor que ya ___ (nosotros) las entradas. (comprar) | hayamos comprado | <b>hayamos comprado</b>. | Gut, dass wir die Karten schon gekauft haben.
"""
