"""Themen-Zuordnung für den Wortschatz.

Nomen (und einige andere Wörter) werden hier Themen zugeordnet. Was nicht
zugeordnet ist, landet nach Wortart in „Verben“, „Eigenschaften“,
„Kleine Wörter & Ausdrücke“, „Redewendungen“ oder „Begriffe & Abstraktes“.
"""

TOPIC_INFO = {
    # key: (Name, Emoji)  – Reihenfolge = Reihenfolge der Lektionen
    "zeit": ("Zeit & Zahlen", "🕒"),
    "menschen": ("Familie & Menschen", "👪"),
    "essen": ("Essen & Trinken", "🍎"),
    "haus": ("Wohnen & Haushalt", "🏠"),
    "kleidung": ("Kleidung & Pflege", "👕"),
    "koerper": ("Körper & Gesundheit", "🩺"),
    "stadt": ("Stadt & Geschäfte", "🏙️"),
    "reisen": ("Reisen & Verkehr", "🚆"),
    "natur": ("Natur & Wetter", "🌳"),
    "tiere": ("Tiere", "🐾"),
    "schule": ("Schule & Wissen", "🎓"),
    "beruf": ("Arbeit & Beruf", "💼"),
    "geld": ("Geld, Einkauf & Ämter", "💶"),
    "technik": ("Technik & Medien", "💻"),
    "freizeit": ("Freizeit & Kultur", "🎭"),
    "gefuehle": ("Gefühle & Charakter", "💭"),
    "gesellschaft": ("Politik, Recht & Gesellschaft", "⚖️"),
    "wirtschaft": ("Wirtschaft & Umwelt", "📈"),
    "sinne": ("Sinne & Geräusche", "👂"),
    "umgang": ("Umgangssprache", "😎"),
    "allgemein": ("Begriffe & Abstraktes", "🧩"),
    "verben": ("Verben", "🏃"),
    "adjektive": ("Eigenschaften", "🎨"),
    "woerter": ("Kleine Wörter & Ausdrücke", "🔗"),
    "redewendungen": ("Redewendungen", "💬"),
}

_TAGS = {
    "zeit": """el día; la noche; el año; la semana; el mes; la hora; el número; la mañana; la tarde;
        el fin de semana; el lunes; el martes; el miércoles; el jueves; el viernes; el sábado; el domingo;
        enero; febrero; marzo; abril; mayo; junio; julio; agosto; septiembre; octubre; noviembre; diciembre;
        uno; dos; tres; cuatro; cinco; seis; siete; ocho; nueve; diez; cien; mil;
        el verano; el invierno; la primavera; el otoño; el minuto; el segundo; el momento; la fecha;
        el mediodía; el siglo; el pasado; el futuro; el presente; el kilómetro; el promedio; la cifra;
        el peso; la estadística; el porcentaje; la proporción; la muestra""",
    "menschen": """el hombre; la mujer; la madre; el padre; el hermano; la hermana; el amigo; el niño;
        el nombre; la familia; el hijo; la hija; el bebé; la chica; el chico; el señor; la señora;
        la persona; la gente; el marido; la esposa; el nieto; el vecino; el abuelo; el tío; el primo;
        la pareja; el matrimonio; el divorcio; la infancia; la juventud; la vejez; la muerte;
        el nacimiento; la novia; el sobrino; la sobrina; los suegros; el cuñado""",
    "essen": """el agua; el pan; la leche; la comida; el café; el té; la manzana; la fruta; la verdura;
        el pescado; la carne; el queso; el huevo; el vino; la cerveza; el desayuno; la cena;
        el cuchillo; el tenedor; la cuchara; el plato; el vaso; la botella; el pastel;
        el plátano; el arroz; la sal; el azúcar; el pollo; la sopa; el helado; el chocolate; el zumo;
        la naranja; el tomate; la patata; la ensalada; el almuerzo; el jamón; la mantequilla; el aceite;
        el ajo; la cebolla; la zanahoria; el limón; la fresa; la uva; la pera; la galleta; la tarta;
        el bocadillo; la harina; la pimienta; el postre; la bebida; la miga; la corteza; la yema; la clara;
        la nata; la mostaza; el vinagre; la canela; el perejil; el puerro; la berenjena; el calabacín;
        la coliflor; el pepino; la seta; el garbanzo; la lenteja; la almendra; la nuez; el cordero;
        la ternera; el marisco; la gamba; el pulpo; el calamar; la sardina; el atún; el bacalao;
        el salmón; la trucha; la caña; la tapa; la ración; el pincho; la sobremesa; la ronda;
        el brindis; la propina""",
    "haus": """la casa; la mesa; la silla; la puerta; la ventana; la cocina; el baño; el dormitorio; la cama;
        la llave; la nevera; el suelo; la pared; el techo; la escalera; el jardín; la herramienta;
        el alquiler; el piso; el ascensor; el mantel; el hogar; el destornillador; el martillo; el clavo;
        la habitación; el salón; el armario; el sofá; la lámpara; el espejo; la ducha; el jabón;
        la toalla; el cepillo de dientes; la basura; la planta; el balcón; la terraza; la luz;
        la almohada; la manta; la sábana; el cajón; la estantería; la alfombra; la cortina; el grifo;
        el fregadero; el horno; el microondas; la lavadora; la sartén; la olla; la taza; el enchufe;
        la bombilla; el cubo; la escoba; las tijeras; la aguja; el hilo; el inquilino; el propietario;
        el taladro; el tornillo; la tuerca; la cinta adhesiva; el pegamento; la cuerda; la cadena;
        el candado; la cerradura; el timbre; el felpudo; la persiana; el desván; el sótano; el trastero;
        la chimenea; el tejado; el azulejo; el desagüe; la tubería; el radiador; la manguera;
        el rastrillo; la pala; la carretilla; el cortacésped; el seto; el césped; la valla; la maceta;
        el colador; la batidora; el abrelatas; el sacacorchos; el rallador; el delantal;
        la calefacción; el aire acondicionado; el contenedor; el vecindario; el portero; la fianza;
        la hipoteca; el dedal; el ovillo; la percha""",
    "kleidung": """la ropa; los zapatos; la camisa; el pantalón; el vestido; el paraguas; las gafas; el reloj;
        la cartera; la chaqueta; el abrigo; la falda; el jersey; la camiseta; los calcetines;
        el sombrero; la bufanda; los guantes; el bolso; la bolsa; el cinturón; el botón; la cremallera;
        el bolsillo; la mochila; el monedero; el traje; la corbata; el pijama; las zapatillas; las botas;
        la moda; el pañuelo; el abanico; el cepillo; el peine; la cuchilla; el pintalabios;
        el esmalte de uñas; el champú; la crema solar; el desodorante; el chándal; las chanclas;
        el bañador; el sujetador; los calzoncillos; el chaleco; la gabardina; el pendiente; el collar;
        la pulsera; el anillo""",
    "koerper": """la cabeza; la mano; el pie; el ojo; la boca; el pelo; el corazón; el médico; el hospital;
        la salud; la enfermedad; el dolor; la receta; la herida; la cara; la nariz; la oreja; el diente;
        el brazo; la pierna; el dedo; el estómago; la sangre; el cuello; el cuerpo; la pastilla;
        la fiebre; la tos; el resfriado; la gripe; el dentista; la ambulancia; el seguro; el accidente;
        la consulta; el análisis; la radiografía; la operación; el tratamiento; el paciente; la alergia;
        la vacuna; la dieta; la vista; el cansancio; el estrés; la célula; el cerebro; el nervio;
        el músculo; el hueso; la piel; el órgano; el riñón; la garganta; la frente; la mejilla; el labio;
        la lengua; la uña; el pecho; el escalofrío; la ampolla; el moratón; la cicatriz; la muñeca;
        el tobillo; la rodilla; el codo; la ceja; la pestaña; el hombro; la espalda; el pulmón;
        el hígado; la jaqueca; el mareo; la náusea; el picor; la tirita; la venda; la escayola;
        la muleta; la camilla; el quirófano; la anestesia; el esguince; la fractura; la hinchazón;
        el sarpullido; la muela; la encía; el párpado; la nuca; la mandíbula; la axila; el talón;
        la pantorrilla; el muslo; la columna; el centro de salud; la urgencia; el golpe; la quemadura;
        la picadura; la cirugía; el embarazo; el parto""",
    "stadt": """la calle; la ciudad; la tienda; el mercado; el pueblo; el país; el barrio; el ayuntamiento;
        el puente; la fábrica; la esquina; el parque; el museo; el restaurante; el hotel; el banco;
        la plaza; el cine; la oficina; el edificio; el puerto; la farmacia; la panadería;
        el supermercado; la biblioteca; la universidad; la iglesia; el castillo; el centro; el taller;
        el puesto; el kiosco; el estanco; la ferretería; la papelería; la droguería; la joyería;
        la floristería; la lavandería; la tintorería; la frutería; la pescadería; la carnicería""",
    "reisen": """el coche; el tren; el avión; el autobús; la estación; el aeropuerto; el viaje; la maleta;
        la acera; el semáforo; la multa; la bicicleta; el barco; el metro; la carretera; el camino;
        la parada; el pasaporte; el carné de conducir; la frontera; la aduana; el equipaje; la reserva;
        el vuelo; el asiento; el horario; la salida; la entrada; la llegada; el mapa; la gasolina;
        la rueda; el camión; la moto; la costa; el turista; el recuerdo; la excursión; el paisaje;
        el atasco; el arcén; el peaje; el andén; el retraso; el norte; el sur; el este; el oeste;
        la postal; el peatón; el paso de peatones; la rotonda; el aparcamiento; el garaje;
        el pinchazo; la grúa; el maletero; el volante; el freno; el intermitente; el parabrisas;
        el retrovisor; el cinturón de seguridad; el claxon; el depósito; el embrague; el atropello;
        el choque""",
    "natur": """el sol; la playa; el mar; el tiempo; la lluvia; la nieve; el río; la montaña; el árbol; la flor;
        la isla; el bosque; el lago; el cielo; la luna; la estrella; el viento; la nube; el mundo;
        el incendio; la tormenta; el terremoto; la cosecha; el rebaño; la orilla; la cumbre;
        el acantilado; la llanura; el desierto; la cueva; el charco; el relámpago; el trueno; la niebla;
        el granizo; la ola; la ráfaga; el bochorno; el remanso; el atardecer; el amanecer; la brizna;
        el rocío; la escarcha; la ventisca; el campo; la hierba; la tierra; la piedra; la arena;
        el fuego; el aire; el calor; la selva; la granja; la rama; la raíz; la semilla; el clima;
        la temperatura; la inundación; el huracán; la ola de calor; el volcán; el arroyo; la colina;
        el valle; la sierra; el pantano; la cascada; el glaciar; la pendiente; el barranco; la bahía;
        el faro; el muelle; el horizonte; la sombra; el arco iris; el musgo; el helecho; el roble;
        el pino; el abeto; el olivo; el tronco; la espina; el tallo; el pétalo; el embalse;
        el chubasco; la llovizna; el aguacero; la helada; el deshielo; el vendaval; el torbellino;
        el vaho; la bruma; el oleaje; el remolino; el cauce; el estuario; el páramo; la estepa;
        la ladera; el despeñadero; el hielo; el ocaso; el albor""",
    "tiere": """el perro; el gato; el pájaro; la ardilla; el búho; la hormiga; la abeja; el animal; el caballo;
        la vaca; el pez; el pato; el cerdo; la oveja; el ratón; el león; el oso; el mono; el conejo;
        la gallina; la serpiente; el insecto; la mosca; el mosquito; la araña; la mariposa;
        el tiburón; la ballena; el lobo; el zorro; el águila; el ciervo; el jabalí; el erizo; el topo;
        la liebre; la tortuga; la rana; el sapo; el caracol; el gusano; la avispa; la cigüeña;
        la golondrina; el gorrión; la paloma; el cuervo; la gaviota; el loro; el pavo; el gallo;
        el burro; la cabra; el toro; la foca; el delfín; la medusa; el cangrejo; la cola; la pluma;
        el pico; la pata; la garra; el cuerno; la especie""",
    "schule": """el libro; la escuela; la pregunta; la respuesta; la palabra; el idioma; la investigación;
        el conocimiento; la habilidad; el profesor; el estudiante; la clase; el alumno; el examen;
        la lección; el ejercicio; el cuaderno; el lápiz; el bolígrafo; el papel; la hoja; el dibujo;
        la asignatura; la nota; el título; la carrera; la beca; la matrícula; el instituto;
        el colegio; el aula; la pizarra; los deberes; la ciencia; las matemáticas; la física;
        la química; el aprendizaje; la enseñanza; la hipótesis; la teoría; la práctica; el ensayo;
        la reseña; el índice; el capítulo; el párrafo; el refrán; la metáfora; el significado;
        el sentido; el malentendido; la conclusión; la evidencia; el criterio; la perspectiva;
        la paradoja; el dilema""",
    "beruf": """el trabajo; la empresa; el jefe; el sueldo; la reunión; el requisito; la solicitud;
        el plazo; el contrato; la huelga; el desempleo; la jubilación; la plantilla; el presupuesto;
        el trámite; la sucursal; la pauta; el camarero; el cocinero; el policía; el conductor;
        el enfermero; el ingeniero; el vendedor; el compañero; el empleo; la entrevista;
        el currículum; la experiencia; el proyecto; el informe; el descanso; el empresario;
        el empleado; el trabajador; el paro; el sindicato; el salario; la compañía; la sede;
        el departamento; el cargo; el ascenso; el despido; la dimisión; la jornada; las horas extra;
        el turno; la formación; las prácticas; el becario; la competencia; el mecánico; el fontanero;
        el electricista; el peluquero; el carnicero; el panadero; el cartero; el bombero; el piloto;
        el arquitecto; el científico; la oferta de empleo; el candidato; el desafío;
        la responsabilidad; la iniciativa; el liderazgo; la gestión; la planificación; la estrategia;
        la táctica; la prioridad; el balance; el indicador""",
    "geld": """el dinero; el precio; la cuenta; el billete; la oferta; el cliente; la firma; la tasa;
        el sello; el sobre; el buzón; la tarjeta; la factura; el recibo; el cajero automático;
        la tarjeta de crédito; la moneda; el cambio; el descuento; las rebajas; el escaparate;
        el probador; la talla; el producto; la marca; la calidad; la cantidad; la medida; el interés;
        la cuenta corriente; la transferencia; la nómina; el formulario; el documento;
        el certificado; el DNI; la ventanilla; el funcionario; la oficina de correos; el paquete;
        el destinatario; el remitente; la dirección; el código postal""",
    "technik": """el ordenador; la pantalla; el correo electrónico; la carta; el periódico; la noticia;
        el teléfono; el móvil; la televisión; la impresora; el teclado; la contraseña; el archivo;
        la página; el mensaje; la llamada; la prensa; el periodista; el artículo; el anuncio;
        la publicidad; el programa; la serie; el canal; la red social; la aplicación; la página web;
        el usuario; la batería; el cargador; la señal; la conexión; el dispositivo; la máquina;
        el motor; el combustible; el invento; el descubrimiento; el experimento; el laboratorio""",
    "freizeit": """las vacaciones; la boda; el cumpleaños; el regalo; la fiesta; la canción; la película;
        el cuadro; el gimnasio; el ocio; la música; el juego; la pelota; el deporte; el fútbol;
        el equipo; el arte; el teatro; el concierto; la exposición; el escritor; el pintor; la novela;
        el poema; la obra; el personaje; el actor; la cultura; la tradición; el concurso;
        el campeonato; el rival; el entrenador; el árbitro; el aficionado; el espectador;
        el escenario; el estreno; la taquilla; el pañal; el biberón; el chupete; el cochecito;
        la cuna; el columpio; el tobogán; la cometa; el sonajero; el juguete; el disfraz; el petardo;
        los fuegos artificiales; la verbena; la feria; la noria; la siesta""",
    "gefuehle": """el miedo; la alegría; la tristeza; la vergüenza; el comportamiento; la amistad;
        el compromiso; la confianza; la duda; la sospecha; el rasgo; la certeza; el orgullo;
        la envidia; la culpa; el desdén; el rencor; la añoranza; el anhelo; el desengaño; el agobio;
        el despiste; la pereza; la soberbia; la codicia; la desidia; el ahínco; la pesadumbre;
        el desasosiego; la congoja; el cariño; el beso; el abrazo; la sonrisa; el humor; la sorpresa;
        la suerte; la broma; el chiste; el carácter; la personalidad; la paciencia; la curiosidad;
        el respeto; la soledad; el aburrimiento; el enfado; la esperanza; la ilusión; la emoción;
        el sentimiento; el deseo; la mente; el pensamiento; la memoria; la imaginación;
        la creatividad; la inteligencia; la capacidad; el talento; la actitud; la conducta;
        el hábito; el valor; la creencia; el prejuicio; la ética; la moral; la conciencia;
        la dignidad; la integridad; la lealtad; la traición; la hipocresía; la ambición;
        la generosidad; la humildad; la vanidad; la arrogancia; el egoísmo; la empatía;
        la solidaridad; la compasión; el remordimiento; la nostalgia; la frustración; la ansiedad;
        la angustia; el pánico; el alivio; la satisfacción; la ternura; la admiración; el asombro;
        el entusiasmo; la jactancia; la altanería; la mesura; la probidad; la entereza; la flaqueza;
        el desvelo; el desaire; el agravio; el escarnio; la mofa; la osadía; la temeridad;
        la cordura; la sensatez; la lucidez; la ofuscación; el ensimismamiento; el arrobamiento;
        el sopor; la modorra; el hastío; el tedio; la desazón; el recelo; la saña; la inquina;
        la ojeriza""",
    "gesellschaft": """la ley; el gobierno; la guerra; la paz; la sociedad; el ciudadano; el castigo;
        la venganza; la herencia; el testigo; el juicio; el abogado; la cárcel; el delito; el ladrón;
        la mentira; el engaño; la tregua; la religión; la política; el rey; la reina; el presidente;
        el ministro; las elecciones; el voto; la democracia; el derecho; la libertad; la igualdad;
        la justicia; la policía; el ejército; el soldado; el estado; la región; la capital;
        el habitante; la población; el extranjero; el inmigrante; la manifestación; la crisis;
        el juez; el tribunal; la sentencia; la denuncia; el robo; el asesinato; la víctima;
        el sospechoso; la prueba; el crimen; la seguridad; la norma; la regla; la obligación;
        el voluntario; la asociación; la organización; la comunidad; la mayoría; la minoría;
        la discriminación; el hambre; la desigualdad; el poder; la autoridad; el alcalde;
        el diputado; la constitución; la reforma; la subvención; la sanidad; la educación;
        la corrupción; el soborno; el fraude; el chantaje; el secuestro; el rehén; el atentado;
        el refugiado; el asilo; la integración; la convivencia; la tolerancia; el conflicto;
        la negociación; el tratado; la alianza; el partido político; la campaña;
        la opinión pública; la oposición; el ministerio; la emigración; la inmigración;
        el éxodo rural; la natalidad; el envejecimiento; la esperanza de vida; la calidad de vida;
        el bienestar; el estilo de vida; el atracador; el carterista; el timador; la comisaría;
        el calabozo; las esposas; la coartada; la querella; el indulto; la condena;
        el empadronamiento""",
    "wirtschaft": """el desarrollo; el crecimiento; el impuesto; la deuda; el préstamo; el ahorro;
        la inversión; el beneficio; la pérdida; el medio ambiente; la contaminación; la sequía;
        la escasez; la riqueza; la pobreza; la economía; el consumidor; la demanda; el gasto;
        el ingreso; el comercio; la exportación; el negocio; la venta; la compra; el envío;
        el pedido; la entrega; la garantía; la reclamación; el cambio climático; la energía;
        el petróleo; el carbón; la electricidad; los residuos; el plástico; el vidrio;
        la naturaleza; el recurso; el agua potable; la deuda pública; el déficit; la inflación;
        el mercado de valores; la acción; el accionista; el tipo de interés; la recesión;
        la quiebra; la globalización; el consumo; el patrocinador""",
    "sinne": """el ruido; el olor; el sabor; el resplandor; el destello; el chasquido; el crujido;
        el estruendo; el murmullo; el zumbido; el aullido; el ladrido; el rugido; el jadeo;
        el balbuceo; el chirrido; el tintineo; el aleteo; el color""",
    "umgang": """el curro; la peña; el colega; el chaval; el chiringuito; la resaca; el chollo; el rollo;
        el lío; la bronca; el cotilleo; el chivato; el empollón; el gorrón; el caradura; la movida;
        el botellón; el bocata; la birra; el atracón; el bajón; el chapuzón; el empujón; el pellizco;
        el portazo; el resbalón; el tropiezo; el bostezo; el estornudo; el hipo; el sofoco;
        el berrinche; la rabieta; el capricho; el antojo; el despilfarro; la chapuza;
        el desbarajuste; el jaleo; el barullo; el apaño; el truco; el timo""",
}


def _build():
    out = {}
    for topic, text in _TAGS.items():
        for es in text.replace("\n", " ").split(";"):
            es = es.strip()
            if es and es not in out:
                out[es] = topic
    return out


TAG_BY_WORD = _build()
