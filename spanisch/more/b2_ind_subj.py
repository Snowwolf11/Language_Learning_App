RAW = """
## ind_subj
M | Está claro que ___ la culpa. | *tiene ; tenga | Gewissheit → Indikativ. | Es ist klar, dass er schuld ist.
M | No está claro que ___ la culpa. | *tenga ; tiene | Verneinte Gewissheit → Subjuntivo. | Es ist nicht klar, dass er schuld ist.
M | Pienso que ___ una buena idea. | *es ; sea | Meinung → Indikativ. | Ich denke, dass es eine gute Idee ist.
M | No pienso que ___ una buena idea. | *sea ; es | Verneinte Meinung → Subjuntivo. | Ich denke nicht, dass es eine gute Idee ist.
M | Es cierto que ___ mucho. | *trabaja ; trabaje | Feststellung → Indikativ. | Es stimmt, dass er viel arbeitet.
M | No es cierto que ___ mucho. | *trabaje ; trabaja | Verneinte Feststellung → Subjuntivo. | Es stimmt nicht, dass er viel arbeitet.
M | Me imagino que ___ cansado. | *estás ; estés | Vermutung mit <i>imaginarse</i> → Indikativ. | Ich nehme an, dass du müde bist.
M | Supongo que ___ (ellos) mañana. | *vendrán ; vengan | <i>suponer que</i> → Indikativ. | Ich nehme an, dass sie morgen kommen.
M | Es evidente que no ___ dinero. | *tienen ; tengan | Tatsache → Indikativ. | Es ist offensichtlich, dass sie kein Geld haben.
M | Es lógico que ___ enfadado. | *esté ; está | Bewertung → Subjuntivo. | Es ist verständlich, dass er verärgert ist.
M | Es una lástima que no ___ venir. | *puedas ; puedes | Bewertung → Subjuntivo. | Es ist schade, dass du nicht kommen kannst.
M | Conozco a una chica que ___ cinco idiomas. | *habla ; hable | Bekannte Person → Indikativ. | Ich kenne ein Mädchen, das fünf Sprachen spricht.
M | ¿Conoces a alguien que ___ cinco idiomas? | *hable ; habla | Gesucht, unbekannt → Subjuntivo. | Kennst du jemanden, der fünf Sprachen spricht?
M | Necesito un abogado que ___ experiencia. | *tenga ; tiene | Gesucht → Subjuntivo. | Ich brauche einen Anwalt, der Erfahrung hat.
M | Tengo un abogado que ___ mucha experiencia. | *tiene ; tenga | Real existierend → Indikativ. | Ich habe einen Anwalt, der viel Erfahrung hat.
M | No conozco a nadie que ___ tan bien. | *cocine ; cocina | Nicht existierend → Subjuntivo. | Ich kenne niemanden, der so gut kocht.
M | Los que ___ terminado pueden irse. | *hayan ; han | Unbestimmt, wer auch immer → Subjuntivo. | Wer fertig ist, darf gehen.
M | Los que ___ terminado se han ido. | *habían ; hubieran | Konkrete Personen, Tatsache → Indikativ. | Die, die fertig waren, sind gegangen.
M | Cuando ___ mayor, seré piloto. | *sea ; soy | cuando + Zukunft → Subjuntivo. | Wenn ich groß bin, werde ich Pilot.
M | Cuando ___ pequeño, quería ser piloto. | *era ; fuera | Vergangenheit → Indikativ. | Als ich klein war, wollte ich Pilot werden.
M | Te espero hasta que ___. | *termines ; terminas | hasta que + Zukunft → Subjuntivo. | Ich warte auf dich, bis du fertig bist.
M | Siempre espero hasta que ___. | *termina ; termine | Gewohnheit → Indikativ. | Ich warte immer, bis er fertig ist.
M | En cuanto ___, te aviso. | *sepa ; sé | en cuanto + Zukunft → Subjuntivo. | Sobald ich es weiß, sage ich dir Bescheid.
M | En cuanto lo ___, te avisé. | *supe ; supiera | Vergangenheit → Indikativ. | Sobald ich es wusste, sagte ich dir Bescheid.
M | Después de que ___ (vosotros), limpiaremos. | *os vayáis ; os vais | Zukunft → Subjuntivo. | Nachdem ihr gegangen seid, putzen wir.
M | Aunque ___ caro, lo compré. | *era ; fuera | Tatsache (es war teuer) → Indikativ. | Obwohl es teuer war, habe ich es gekauft.
M | Aunque ___ caro, lo compraré. (Ich weiß den Preis noch nicht.) | *sea ; es | Unbekannt / egal → Subjuntivo. | Selbst wenn es teuer ist, werde ich es kaufen.
M | Aunque ___ cansado, voy a ir. (Ich bin wirklich müde.) | *estoy ; esté | Tatsache → Indikativ. | Obwohl ich müde bin, gehe ich hin.
M | Por mucho que ___, no lo conseguirás. | *insistas ; insistes | <b>por mucho que</b> (so sehr auch) → Subjuntivo. | So sehr du auch darauf bestehst, du wirst es nicht schaffen.
M | Lo hice sin que nadie me ___. | *ayudara ; ayudó | <b>sin que</b> → Subjuntivo. | Ich habe es gemacht, ohne dass mir jemand half.
M | Lo hice porque nadie me ___. | *ayudó ; ayudara | Grund (porque) → Indikativ. | Ich habe es gemacht, weil mir niemand half.
M | Ya que ___ aquí, ayúdame. | *estás ; estés | <b>ya que</b> (da ja) → Indikativ. | Da du schon hier bist, hilf mir.
M | Me sorprende que no ___ nada. | *sepas ; sabes | Gefühl → Subjuntivo. | Es überrascht mich, dass du nichts weißt.
M | Me molesta que ___ tarde. | *llegues ; llegas | Gefühl → Subjuntivo. | Es stört mich, dass du zu spät kommst.
M | Quizás ___ razón. (ich halte es für unwahrscheinlich) | *tengas ; tienes | Zweifel betont → Subjuntivo. | Vielleicht hast du recht.
M | Puede ser que ___ (ellos) perdido el tren. | *hayan ; han | <b>puede ser que</b> → Subjuntivo. | Es kann sein, dass sie den Zug verpasst haben.
M | No dije que ___ tonto. | *fueras ; eras | Verneinte Aussage → Subjuntivo. | Ich habe nicht gesagt, dass du dumm bist.
M | Te dije que ___ tarde. (Information) | *era ; fuera | Mitteilung → Indikativ. | Ich habe dir gesagt, dass es spät war.
M | Te dije que ___ antes. (Aufforderung) | *vinieras ; venías | Aufforderung → Subjuntivo. | Ich habe dir gesagt, du sollst früher kommen.
G | No creo que ___ (ellos) a tiempo. (llegar) | lleguen | Zweifel → <b>lleguen</b>. | Ich glaube nicht, dass sie rechtzeitig ankommen.
G | Busco un hotel que ___ barato. (ser) | sea | Gesucht → <b>sea</b>. | Ich suche ein Hotel, das billig ist.
G | Cuando ___ (tú) a Madrid, visita el Prado. (ir) | vayas | cuando + Zukunft → <b>vayas</b>. | Wenn du nach Madrid fährst, besuch den Prado.
G | Es posible que ___ (nosotros) mañana. (salir) | salgamos | Möglichkeit → <b>salgamos</b>. | Es ist möglich, dass wir morgen losfahren.
G | No hay quien te ___. (entender) | entienda | <b>no hay quien</b> → Subjuntivo: entienda. | Dich versteht keiner.
G | Hablaré con él antes de que ___. (irse) | se vaya | antes de que → <b>se vaya</b>. | Ich spreche mit ihm, bevor er geht.
G | Es verdad que ___ (yo) poco. (dormir) | duermo | Feststellung → Indikativ: <b>duermo</b>. | Es stimmt, dass ich wenig schlafe.
G | Haz lo que te ___ la gana. (dar) | dé | <b>lo que te dé la gana</b> = was immer du willst. | Mach, wozu du Lust hast.
G | Por más que ___ (yo), no lo entiendo. (leer) | lea ; leo | <b>por más que</b> + Subjuntivo (oder Indikativ als Tatsache). | So viel ich auch lese, ich verstehe es nicht.
M | Es mag sein, dass er recht hat. | *Puede que tenga razón. ; Puede que tiene razón. ; Puede tener que razón. | <b>puede que</b> → Subjuntivo. | tener razón = recht haben
M | Ich glaube nicht, dass es funktioniert. | *No creo que funcione. ; No creo que funciona. ; Creo que no funcione. | Verneinter Glaube → Subjuntivo. | funcionar = funktionieren
M | Sobald du ankommst, ruf mich an. | *En cuanto llegues, llámame. ; En cuanto llegas, llámame. ; En cuanto llegarás, llámame. | Zukunft → Subjuntivo. | llegar = ankommen
M | Wer mitkommen will, soll Bescheid sagen. | *Quien quiera venir, que avise. ; Quien quiere venir, que avisa. ; Quien quiera venir, avisa. | Unbestimmte Person → <b>quiera</b>; Aufforderung „soll“ → <b>que avise</b>. | avisar = Bescheid sagen
M | Mich freut, dass es dir gut geht. | *Me alegra que estés bien. ; Me alegra que estás bien. ; Me alegra estar bien. | Gefühl + anderes Subjekt → Subjuntivo. | alegrar = freuen
M | Ich suche jemanden, der mir hilft. | *Busco a alguien que me ayude. ; Busco a alguien que me ayuda. ; Busco alguien quien me ayude. | Gesucht → Subjuntivo; Person mit <b>a</b>. | ayudar = helfen
"""
