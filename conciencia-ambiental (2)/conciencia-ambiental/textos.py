"""
Textos de la aplicación en Español (es) y Portugués (pt).
Textos do aplicativo em Espanhol (es) e Português (pt).
"""

ORDEN = ["ECO", "ANT", "TEC", "ACT", "APA"]

IDIOMAS = {"es": "🇪🇸 Español", "pt": "🇧🇷 Português"}

TIPOS_BASE = {
    "ECO": {"emoji": "🌿", "color": "#2E7D32"},
    "ANT": {"emoji": "🏙️", "color": "#1565C0"},
    "TEC": {"emoji": "⚙️", "color": "#6A1B9A"},
    "ACT": {"emoji": "📣", "color": "#E65100"},
    "APA": {"emoji": "😐", "color": "#757575"},
}

# ---------------------------------------------------------------------------
# TIPOS DE CONCIENCIA AMBIENTAL / TIPOS DE CONSCIÊNCIA AMBIENTAL
# ---------------------------------------------------------------------------
TIPOS = {
    "es": {
        "ECO": {
            "nombre": "Ecocéntrica",
            "descripcion": (
                "Valora la naturaleza por sí misma, independientemente de su utilidad "
                "para el ser humano. Siente una conexión emocional y ética con los "
                "seres vivos y los ecosistemas."
            ),
            "caracteristicas": [
                "Respeto por todas las formas de vida.",
                "Sensibilidad emocional ante la pérdida de naturaleza y especies.",
                "Disposición a renunciar a comodidades o beneficios económicos para proteger ecosistemas.",
                "Se ve como parte de la naturaleza, no como su dueño.",
            ],
            "fortalezas": [
                "Motivación ética fuerte y estable.",
                "Defensa activa de la biodiversidad.",
                "Tendencia al consumo responsable.",
            ],
            "mejorar": [
                "Puede quedarse en la sensibilidad sin pasar a la acción colectiva.",
                "Puede subestimar las necesidades sociales y económicas de las personas.",
                "Riesgo de ecoansiedad ante las malas noticias ambientales.",
            ],
            "recomendaciones": [
                "Canaliza tu sensibilidad en voluntariados de conservación o reforestación.",
                "Aprende a dialogar con quienes priorizan el desarrollo económico.",
                "Participa en programas de ciencia ciudadana (monitoreo de aves, flora, agua).",
            ],
            "referencia": "Thompson y Barton (1994); Naess (1973), ecología profunda.",
        },
        "ANT": {
            "nombre": "Antropocéntrica",
            "descripcion": (
                "Protege el ambiente principalmente porque de él dependen la salud, "
                "la economía y la calidad de vida de las personas y de las futuras generaciones."
            ),
            "caracteristicas": [
                "Preocupación centrada en la salud y el bienestar humano.",
                "Valoración utilitaria de los recursos naturales.",
                "Sensibilidad al ahorro y a los incentivos económicos.",
                "Interés por el bienestar de las futuras generaciones.",
            ],
            "fortalezas": [
                "Pragmatismo y sentido práctico.",
                "Facilidad para relacionar el cuidado ambiental con beneficios concretos.",
                "Apertura al desarrollo sostenible.",
            ],
            "mejorar": [
                "Puede justificar daños ambientales si hay beneficio económico.",
                "Menor valoración de especies o ecosistemas «sin utilidad» aparente.",
                "Su conducta proambiental suele depender de incentivos.",
            ],
            "recomendaciones": [
                "Explora el concepto de servicios ecosistémicos y su valor real.",
                "Calcula tu huella ecológica para dimensionar tu impacto.",
                "Reflexiona sobre el valor de las especies más allá de su utilidad.",
            ],
            "referencia": "Thompson y Barton (1994).",
        },
        "TEC": {
            "nombre": "Tecnocéntrica",
            "descripcion": (
                "Confía en que la ciencia, la tecnología y una buena gestión pueden "
                "resolver los problemas ambientales sin cambiar radicalmente el estilo de vida."
            ),
            "caracteristicas": [
                "Optimismo frente a la innovación tecnológica.",
                "Interés por energías renovables, eficiencia y tecnologías verdes.",
                "Enfoque en soluciones técnicas y de gestión.",
                "Cree que crecimiento económico y ambiente son compatibles.",
            ],
            "fortalezas": [
                "Orientación a soluciones concretas.",
                "Adopta pronto innovaciones verdes (LED, paneles solares, vehículos eléctricos).",
                "Visión basada en datos y evidencia.",
            ],
            "mejorar": [
                "Puede delegar toda la responsabilidad en la tecnología.",
                "Riesgo de «efecto rebote»: ahorrar con eficiencia y luego consumir más.",
                "Puede subestimar la necesidad de cambiar hábitos y los límites del planeta.",
            ],
            "recomendaciones": [
                "Combina la tecnología con la reducción del consumo.",
                "Infórmate sobre el efecto rebote (paradoja de Jevons).",
                "Participa en proyectos de innovación social y ambiental en tu comunidad.",
            ],
            "referencia": "O'Riordan (1981), tecnocentrismo vs. ecocentrismo.",
        },
        "ACT": {
            "nombre": "Activa / Proactiva",
            "descripcion": (
                "Transforma su preocupación ambiental en acción personal y colectiva: "
                "participa, organiza, propone y exige cambios."
            ),
            "caracteristicas": [
                "Alta participación ciudadana y comunitaria.",
                "Liderazgo y capacidad de movilizar a otras personas.",
                "Coherencia entre lo que piensa y lo que hace.",
                "Fuerte sentido de justicia ambiental.",
            ],
            "fortalezas": [
                "Genera impacto real y visible en su entorno.",
                "Influye positivamente en otras personas.",
                "Ejerce vigilancia ciudadana sobre proyectos y autoridades.",
            ],
            "mejorar": [
                "Riesgo de agotamiento o desgaste personal.",
                "Puede generar polarización si no dialoga.",
                "Necesita sustentar sus propuestas con evidencia técnica.",
            ],
            "recomendaciones": [
                "Fundamenta tus propuestas con datos y fuentes confiables.",
                "Trabaja en red y cuida tu energía para sostener el compromiso.",
                "Forma a nuevos líderes ambientales en tu comunidad.",
            ],
            "referencia": "Stern (2000); dimensión activa de la conciencia ambiental (Chuliá, 1995; Gomera, 2008).",
        },
        "APA": {
            "nombre": "Apática / Indiferente",
            "descripcion": (
                "Muestra poco interés o poca percepción de responsabilidad frente a los "
                "problemas ambientales; considera que no le afectan o que no puede hacer nada."
            ),
            "caracteristicas": [
                "Baja percepción del riesgo ambiental.",
                "Delega la responsabilidad en otros (gobierno, empresas).",
                "Prioriza la comodidad y el precio.",
                "Escepticismo frente a los problemas ambientales.",
            ],
            "fortalezas": [
                "Gran potencial de cambio con información práctica y cercana.",
                "Pequeños cambios de hábito generan una mejora notable.",
                "Suele responder bien a ejemplos concretos de su entorno.",
            ],
            "mejorar": [
                "Desconocimiento de los impactos de sus hábitos diarios.",
                "Hábitos de alto consumo de agua, energía y plásticos.",
                "Poca participación en iniciativas ambientales.",
            ],
            "recomendaciones": [
                "Empieza con un hábito sencillo: botella reutilizable o apagar luces.",
                "Infórmate sobre los problemas ambientales de tu localidad.",
                "Acompaña a alguien en una actividad ambiental (limpieza, plantación).",
            ],
            "referencia": "Thompson y Barton (1994), apatía ambiental.",
        },
    },
    "pt": {
        "ECO": {
            "nombre": "Ecocêntrica",
            "descripcion": (
                "Valoriza a natureza por si mesma, independentemente de sua utilidade "
                "para o ser humano. Sente uma conexão emocional e ética com os seres "
                "vivos e os ecossistemas."
            ),
            "caracteristicas": [
                "Respeito por todas as formas de vida.",
                "Sensibilidade emocional diante da perda da natureza e de espécies.",
                "Disposição para abrir mão de confortos ou benefícios econômicos para proteger ecossistemas.",
                "Vê-se como parte da natureza, não como sua dona.",
            ],
            "fortalezas": [
                "Motivação ética forte e estável.",
                "Defesa ativa da biodiversidade.",
                "Tendência ao consumo responsável.",
            ],
            "mejorar": [
                "Pode ficar na sensibilidade sem passar à ação coletiva.",
                "Pode subestimar as necessidades sociais e econômicas das pessoas.",
                "Risco de ecoansiedade diante de más notícias ambientais.",
            ],
            "recomendaciones": [
                "Canalize sua sensibilidade em voluntariado de conservação ou reflorestamento.",
                "Aprenda a dialogar com quem prioriza o desenvolvimento econômico.",
                "Participe de programas de ciência cidadã (monitoramento de aves, flora, água).",
            ],
            "referencia": "Thompson e Barton (1994); Naess (1973), ecologia profunda.",
        },
        "ANT": {
            "nombre": "Antropocêntrica",
            "descripcion": (
                "Protege o meio ambiente principalmente porque dele dependem a saúde, "
                "a economia e a qualidade de vida das pessoas e das futuras gerações."
            ),
            "caracteristicas": [
                "Preocupação centrada na saúde e no bem-estar humano.",
                "Valorização utilitária dos recursos naturais.",
                "Sensibilidade à economia de dinheiro e aos incentivos econômicos.",
                "Interesse pelo bem-estar das futuras gerações.",
            ],
            "fortalezas": [
                "Pragmatismo e senso prático.",
                "Facilidade para relacionar o cuidado ambiental com benefícios concretos.",
                "Abertura ao desenvolvimento sustentável.",
            ],
            "mejorar": [
                "Pode justificar danos ambientais se houver benefício econômico.",
                "Menor valorização de espécies ou ecossistemas «sem utilidade» aparente.",
                "Seu comportamento pró-ambiental costuma depender de incentivos.",
            ],
            "recomendaciones": [
                "Explore o conceito de serviços ecossistêmicos e seu valor real.",
                "Calcule sua pegada ecológica para dimensionar seu impacto.",
                "Reflita sobre o valor das espécies além de sua utilidade.",
            ],
            "referencia": "Thompson e Barton (1994).",
        },
        "TEC": {
            "nombre": "Tecnocêntrica",
            "descripcion": (
                "Confia que a ciência, a tecnologia e uma boa gestão podem resolver os "
                "problemas ambientais sem mudar radicalmente o estilo de vida."
            ),
            "caracteristicas": [
                "Otimismo em relação à inovação tecnológica.",
                "Interesse por energias renováveis, eficiência e tecnologias verdes.",
                "Foco em soluções técnicas e de gestão.",
                "Acredita que crescimento econômico e meio ambiente são compatíveis.",
            ],
            "fortalezas": [
                "Orientação para soluções concretas.",
                "Adota cedo inovações verdes (LED, painéis solares, veículos elétricos).",
                "Visão baseada em dados e evidências.",
            ],
            "mejorar": [
                "Pode delegar toda a responsabilidade à tecnologia.",
                "Risco de «efeito rebote»: economizar com eficiência e depois consumir mais.",
                "Pode subestimar a necessidade de mudar hábitos e os limites do planeta.",
            ],
            "recomendaciones": [
                "Combine a tecnologia com a redução do consumo.",
                "Informe-se sobre o efeito rebote (paradoxo de Jevons).",
                "Participe de projetos de inovação social e ambiental na sua comunidade.",
            ],
            "referencia": "O'Riordan (1981), tecnocentrismo vs. ecocentrismo.",
        },
        "ACT": {
            "nombre": "Ativa / Proativa",
            "descripcion": (
                "Transforma sua preocupação ambiental em ação pessoal e coletiva: "
                "participa, organiza, propõe e exige mudanças."
            ),
            "caracteristicas": [
                "Alta participação cidadã e comunitária.",
                "Liderança e capacidade de mobilizar outras pessoas.",
                "Coerência entre o que pensa e o que faz.",
                "Forte senso de justiça ambiental.",
            ],
            "fortalezas": [
                "Gera impacto real e visível em seu entorno.",
                "Influencia positivamente outras pessoas.",
                "Exerce vigilância cidadã sobre projetos e autoridades.",
            ],
            "mejorar": [
                "Risco de esgotamento ou desgaste pessoal.",
                "Pode gerar polarização se não dialogar.",
                "Precisa sustentar suas propostas com evidências técnicas.",
            ],
            "recomendaciones": [
                "Fundamente suas propostas com dados e fontes confiáveis.",
                "Trabalhe em rede e cuide da sua energia para manter o compromisso.",
                "Forme novas lideranças ambientais na sua comunidade.",
            ],
            "referencia": "Stern (2000); dimensão ativa da consciência ambiental (Chuliá, 1995; Gomera, 2008).",
        },
        "APA": {
            "nombre": "Apática / Indiferente",
            "descripcion": (
                "Demonstra pouco interesse ou pouca percepção de responsabilidade diante "
                "dos problemas ambientais; considera que não a afetam ou que não pode fazer nada."
            ),
            "caracteristicas": [
                "Baixa percepção do risco ambiental.",
                "Delega a responsabilidade a outros (governo, empresas).",
                "Prioriza o conforto e o preço.",
                "Ceticismo em relação aos problemas ambientais.",
            ],
            "fortalezas": [
                "Grande potencial de mudança com informação prática e próxima.",
                "Pequenas mudanças de hábito geram uma melhora notável.",
                "Costuma responder bem a exemplos concretos do seu entorno.",
            ],
            "mejorar": [
                "Desconhecimento dos impactos de seus hábitos diários.",
                "Hábitos de alto consumo de água, energia e plásticos.",
                "Pouca participação em iniciativas ambientais.",
            ],
            "recomendaciones": [
                "Comece com um hábito simples: garrafa reutilizável ou apagar as luzes.",
                "Informe-se sobre os problemas ambientais da sua cidade.",
                "Acompanhe alguém em uma atividade ambiental (limpeza, plantio).",
            ],
            "referencia": "Thompson e Barton (1994), apatia ambiental.",
        },
    },
}

# ---------------------------------------------------------------------------
# PREGUNTAS / PERGUNTAS
# ---------------------------------------------------------------------------
PREGUNTAS = {
    "es": [
        {"texto": "¿Por qué crees que es importante cuidar un bosque?", "opciones": {
            "ECO": "Porque los bosques y sus especies tienen valor por sí mismos.",
            "ANT": "Porque nos dan agua, aire limpio, madera y recursos para vivir.",
            "TEC": "Porque con buena tecnología y gestión podemos aprovecharlos sin agotarlos.",
            "ACT": "Porque si no lo defendemos organizadamente, nadie lo hará.",
            "APA": "No lo he pensado mucho; no me afecta directamente."}},
        {"texto": "Cuando ves basura en la calle o en la playa, tú…", "opciones": {
            "ECO": "Pienso en el daño que causa a los animales y al ecosistema.",
            "ANT": "Me preocupa porque puede afectar la salud de las personas.",
            "TEC": "Pienso que se necesitan mejores sistemas de recolección y reciclaje.",
            "ACT": "La recojo, animo a otros a hacerlo o reporto el problema.",
            "APA": "Sigo mi camino; es responsabilidad del municipio."}},
        {"texto": "Sobre el cambio climático, piensas que…", "opciones": {
            "ECO": "Es una crisis que amenaza a todas las formas de vida del planeta.",
            "ANT": "Es grave porque pone en riesgo la economía y el bienestar humano.",
            "TEC": "La innovación (energías limpias, captura de carbono) lo resolverá.",
            "ACT": "Exige acción ciudadana y presión a gobiernos y empresas ya.",
            "APA": "Se exagera mucho; hay problemas más importantes."}},
        {"texto": "Al comprar un producto, lo que más pesa en tu decisión es…", "opciones": {
            "ECO": "Que no dañe la naturaleza ni a los animales.",
            "ANT": "El precio y que sea bueno para mi salud.",
            "TEC": "Que sea eficiente o innovador (ahorro de energía, tecnología verde).",
            "ACT": "Apoyar a empresas con compromiso ambiental y evitar a las que contaminan.",
            "APA": "Solo el precio y la comodidad."}},
        {"texto": "Sobre el agua que usas en casa…", "opciones": {
            "ECO": "La cuido porque es escasa y de ella dependen ríos y especies.",
            "ANT": "La cuido para pagar menos y para que no le falte a mi familia.",
            "TEC": "Uso dispositivos ahorradores (grifos, inodoros de bajo consumo).",
            "ACT": "La cuido y promuevo campañas de ahorro en mi comunidad.",
            "APA": "No me fijo mucho en cuánta consumo."}},
        {"texto": "Una empresa quiere instalarse cerca de una zona natural. Tú piensas que…", "opciones": {
            "ECO": "Me opongo si daña ecosistemas, aunque genere empleo.",
            "ANT": "Si genera empleo y desarrollo, y se cuida el ambiente, está bien.",
            "TEC": "Es aceptable si usa la mejor tecnología para reducir impactos.",
            "ACT": "Participo en audiencias y consultas para vigilar el proyecto.",
            "APA": "No me interesa mientras no me afecte."}},
        {"texto": "En tu tiempo libre prefieres…", "opciones": {
            "ECO": "Contemplar la naturaleza, caminar u observar aves.",
            "ANT": "Actividades al aire libre que me relajen y mejoren mi salud.",
            "TEC": "Aprender sobre innovaciones, apps o energías renovables.",
            "ACT": "Hacer voluntariado ambiental: limpiezas, reforestación.",
            "APA": "Actividades que no tienen nada que ver con el ambiente."}},
        {"texto": "Sobre el reciclaje…", "opciones": {
            "ECO": "Separo residuos porque reduce la presión sobre la naturaleza.",
            "ANT": "Reciclo cuando obtengo algún beneficio (dinero, puntos, ahorro).",
            "TEC": "Debería automatizarse con plantas modernas de tratamiento.",
            "ACT": "Separo residuos y he motivado a vecinos o compañeros a hacerlo.",
            "APA": "No separo; no creo que sirva de mucho."}},
        {"texto": "Sobre los animales en peligro de extinción…", "opciones": {
            "ECO": "Tienen derecho a existir aunque no nos den ningún beneficio.",
            "ANT": "Importan porque nos aportan medicinas, alimentos o turismo.",
            "TEC": "La ciencia puede salvarlos (bancos genéticos, cría en cautiverio).",
            "ACT": "Hay que apoyar a organizaciones y denunciar la caza y el tráfico.",
            "APA": "Es algo natural; las especies siempre se han extinguido."}},
        {"texto": "Para movilizarte, eliges…", "opciones": {
            "ECO": "El medio que menos contamine, aunque tarde más.",
            "ANT": "El más rápido y cómodo; si además es barato y saludable, mejor.",
            "TEC": "Me interesan los autos eléctricos o híbridos.",
            "ACT": "Bicicleta, caminar o transporte público, y lo promuevo.",
            "APA": "El que me resulte más cómodo, sin pensar en la contaminación."}},
        {"texto": "Sobre la energía en tu hogar…", "opciones": {
            "ECO": "Reduzco el consumo porque generar energía afecta a los ecosistemas.",
            "ANT": "Ahorro luz para pagar menos.",
            "TEC": "Uso focos LED, equipos eficientes o me interesan los paneles solares.",
            "ACT": "Comparto consejos de ahorro y apoyo iniciativas de energía limpia.",
            "APA": "Dejo luces y aparatos encendidos sin preocuparme."}},
        {"texto": "¿Quién es el principal responsable de los problemas ambientales?", "opciones": {
            "ECO": "Un modelo de vida en el que el ser humano se cree dueño de la naturaleza.",
            "ANT": "El gobierno, que debe garantizar la calidad de vida de la población.",
            "TEC": "La falta de ciencia y tecnología aplicada a las soluciones.",
            "ACT": "Todos; la ciudadanía organizada debe exigir cambios.",
            "APA": "No es mi problema."}},
        {"texto": "Cuando ves noticias ambientales…", "opciones": {
            "ECO": "Me conmueven y me entristecen las pérdidas de naturaleza.",
            "ANT": "Me interesan cuando afectan mi salud o mi economía.",
            "TEC": "Me interesan las que hablan de innovaciones y soluciones.",
            "ACT": "Las comparto y busco cómo actuar.",
            "APA": "Las paso de largo."}},
        {"texto": "Sobre los plásticos de un solo uso…", "opciones": {
            "ECO": "Los evito pensando en los mares y la fauna.",
            "ANT": "Los evito si me cuestan dinero (por ejemplo, el cobro de bolsas).",
            "TEC": "Deben reemplazarse por bioplásticos o materiales nuevos.",
            "ACT": "Llevo mi bolsa y botella, y promuevo que se prohíban.",
            "APA": "Los uso sin problema; son prácticos."}},
        {"texto": "Las áreas verdes de tu ciudad son importantes porque…", "opciones": {
            "ECO": "Son hábitat para aves, insectos y plantas.",
            "ANT": "Mejoran la salud y el valor de las viviendas.",
            "TEC": "Pueden gestionarse con riego tecnificado y sensores.",
            "ACT": "Participo en su cuidado o reclamo cuando se descuidan.",
            "APA": "Me da igual si hay un parque o un estacionamiento."}},
        {"texto": "Si te piden firmar una petición ambiental…", "opciones": {
            "ECO": "Firmo si protege ecosistemas o especies.",
            "ANT": "Firmo si beneficia directamente a mi comunidad.",
            "TEC": "Firmo si propone soluciones técnicas viables.",
            "ACT": "Firmo, la difundo y me sumo a las acciones.",
            "APA": "No suelo firmar."}},
        {"texto": "Sobre desarrollo económico y ambiente, crees que…", "opciones": {
            "ECO": "Hay límites naturales que la economía no debe cruzar.",
            "ANT": "El bienestar humano es prioridad, usando la naturaleza de forma sostenible.",
            "TEC": "Son compatibles gracias a la tecnología.",
            "ACT": "Se necesita un cambio de modelo impulsado por la sociedad.",
            "APA": "El desarrollo es lo importante; el ambiente es secundario."}},
        {"texto": "En tu alimentación…", "opciones": {
            "ECO": "Prefiero alimentos producidos con respeto a la naturaleza y a los animales.",
            "ANT": "Elijo lo más saludable para mí y mi familia.",
            "TEC": "Me interesan alimentos innovadores (hidroponía, proteínas alternativas).",
            "ACT": "Compro a productores locales y apoyo ferias o huertos comunitarios.",
            "APA": "Como lo que sea, sin pensar en su impacto."}},
        {"texto": "¿Qué te motiva a cuidar el ambiente?", "opciones": {
            "ECO": "El respeto y la conexión con la naturaleza.",
            "ANT": "Asegurar el bienestar de las personas y de las futuras generaciones.",
            "TEC": "La curiosidad por encontrar soluciones eficientes.",
            "ACT": "Mi sentido de justicia y compromiso social.",
            "APA": "Casi nada me motiva."}},
        {"texto": "¿Con qué frase te identificas más?", "opciones": {
            "ECO": "«Somos parte de la naturaleza, no sus dueños».",
            "ANT": "«Cuidar el planeta es cuidarnos a nosotros mismos».",
            "TEC": "«La ciencia y la tecnología salvarán el planeta».",
            "ACT": "«El cambio empieza cuando actuamos juntos».",
            "APA": "«Lo ambiental no cambia nada en mi vida»."}},
    ],
    "pt": [
        {"texto": "Por que você acha importante cuidar de uma floresta?", "opciones": {
            "ECO": "Porque as florestas e suas espécies têm valor por si mesmas.",
            "ANT": "Porque nos dão água, ar limpo, madeira e recursos para viver.",
            "TEC": "Porque com boa tecnologia e gestão podemos aproveitá-las sem esgotá-las.",
            "ACT": "Porque, se não a defendermos de forma organizada, ninguém o fará.",
            "APA": "Nunca pensei muito nisso; não me afeta diretamente."}},
        {"texto": "Quando você vê lixo na rua ou na praia, você…", "opciones": {
            "ECO": "Penso no dano que causa aos animais e ao ecossistema.",
            "ANT": "Fico preocupado(a) porque pode afetar a saúde das pessoas.",
            "TEC": "Penso que são necessários melhores sistemas de coleta e reciclagem.",
            "ACT": "Recolho, incentivo outros a fazer o mesmo ou denuncio o problema.",
            "APA": "Sigo meu caminho; é responsabilidade da prefeitura."}},
        {"texto": "Sobre as mudanças climáticas, você pensa que…", "opciones": {
            "ECO": "É uma crise que ameaça todas as formas de vida do planeta.",
            "ANT": "É grave porque coloca em risco a economia e o bem-estar humano.",
            "TEC": "A inovação (energias limpas, captura de carbono) vai resolvê-las.",
            "ACT": "Exigem ação cidadã e pressão sobre governos e empresas já.",
            "APA": "É muito exagerado; há problemas mais importantes."}},
        {"texto": "Ao comprar um produto, o que mais pesa na sua decisão é…", "opciones": {
            "ECO": "Que não prejudique a natureza nem os animais.",
            "ANT": "O preço e que seja bom para a minha saúde.",
            "TEC": "Que seja eficiente ou inovador (economia de energia, tecnologia verde).",
            "ACT": "Apoiar empresas com compromisso ambiental e evitar as que poluem.",
            "APA": "Só o preço e a praticidade."}},
        {"texto": "Sobre a água que você usa em casa…", "opciones": {
            "ECO": "Cuido porque é escassa e dela dependem rios e espécies.",
            "ANT": "Cuido para pagar menos e para que não falte para minha família.",
            "TEC": "Uso dispositivos economizadores (torneiras, vasos sanitários de baixo consumo).",
            "ACT": "Cuido e promovo campanhas de economia na minha comunidade.",
            "APA": "Não presto muita atenção em quanto consumo."}},
        {"texto": "Uma empresa quer se instalar perto de uma área natural. Você pensa que…", "opciones": {
            "ECO": "Sou contra se prejudicar ecossistemas, mesmo que gere empregos.",
            "ANT": "Se gerar empregos e desenvolvimento, cuidando do meio ambiente, tudo bem.",
            "TEC": "É aceitável se usar a melhor tecnologia para reduzir os impactos.",
            "ACT": "Participo de audiências e consultas para fiscalizar o projeto.",
            "APA": "Não me interessa, desde que não me afete."}},
        {"texto": "No seu tempo livre, você prefere…", "opciones": {
            "ECO": "Contemplar a natureza, caminhar ou observar aves.",
            "ANT": "Atividades ao ar livre que me relaxem e melhorem minha saúde.",
            "TEC": "Aprender sobre inovações, aplicativos ou energias renováveis.",
            "ACT": "Fazer voluntariado ambiental: limpezas, reflorestamento.",
            "APA": "Atividades que não têm nada a ver com o meio ambiente."}},
        {"texto": "Sobre a reciclagem…", "opciones": {
            "ECO": "Separo o lixo porque reduz a pressão sobre a natureza.",
            "ANT": "Reciclo quando obtenho algum benefício (dinheiro, pontos, economia).",
            "TEC": "Deveria ser automatizada com usinas modernas de tratamento.",
            "ACT": "Separo o lixo e já motivei vizinhos ou colegas a fazer o mesmo.",
            "APA": "Não separo; não acho que adiante muito."}},
        {"texto": "Sobre os animais ameaçados de extinção…", "opciones": {
            "ECO": "Têm direito de existir, mesmo que não nos tragam nenhum benefício.",
            "ANT": "Importam porque nos fornecem remédios, alimentos ou turismo.",
            "TEC": "A ciência pode salvá-los (bancos genéticos, criação em cativeiro).",
            "ACT": "É preciso apoiar organizações e denunciar a caça e o tráfico.",
            "APA": "É algo natural; as espécies sempre se extinguiram."}},
        {"texto": "Para se locomover, você escolhe…", "opciones": {
            "ECO": "O meio que menos polua, mesmo que demore mais.",
            "ANT": "O mais rápido e confortável; se também for barato e saudável, melhor.",
            "TEC": "Tenho interesse por carros elétricos ou híbridos.",
            "ACT": "Bicicleta, caminhada ou transporte público, e incentivo isso.",
            "APA": "O que for mais cômodo, sem pensar na poluição."}},
        {"texto": "Sobre a energia na sua casa…", "opciones": {
            "ECO": "Reduzo o consumo porque gerar energia afeta os ecossistemas.",
            "ANT": "Economizo luz para pagar menos.",
            "TEC": "Uso lâmpadas LED, aparelhos eficientes ou me interesso por painéis solares.",
            "ACT": "Compartilho dicas de economia e apoio iniciativas de energia limpa.",
            "APA": "Deixo luzes e aparelhos ligados sem me preocupar."}},
        {"texto": "Quem é o principal responsável pelos problemas ambientais?", "opciones": {
            "ECO": "Um modelo de vida em que o ser humano se acha dono da natureza.",
            "ANT": "O governo, que deve garantir a qualidade de vida da população.",
            "TEC": "A falta de ciência e tecnologia aplicadas às soluções.",
            "ACT": "Todos nós; a sociedade organizada deve exigir mudanças.",
            "APA": "Não é problema meu."}},
        {"texto": "Quando você vê notícias ambientais…", "opciones": {
            "ECO": "Fico comovido(a) e triste com as perdas da natureza.",
            "ANT": "Me interessam quando afetam minha saúde ou minha economia.",
            "TEC": "Me interessam as que falam de inovações e soluções.",
            "ACT": "Compartilho e procuro saber como agir.",
            "APA": "Passo direto."}},
        {"texto": "Sobre os plásticos descartáveis…", "opciones": {
            "ECO": "Evito pensando nos mares e na fauna.",
            "ANT": "Evito quando me custam dinheiro (por exemplo, a cobrança de sacolas).",
            "TEC": "Devem ser substituídos por bioplásticos ou novos materiais.",
            "ACT": "Levo minha sacola e garrafa, e defendo que sejam proibidos.",
            "APA": "Uso sem problema; são práticos."}},
        {"texto": "As áreas verdes da sua cidade são importantes porque…", "opciones": {
            "ECO": "São habitat para aves, insetos e plantas.",
            "ANT": "Melhoram a saúde e valorizam os imóveis.",
            "TEC": "Podem ser geridas com irrigação tecnificada e sensores.",
            "ACT": "Participo do seu cuidado ou reclamo quando são abandonadas.",
            "APA": "Tanto faz se há um parque ou um estacionamento."}},
        {"texto": "Se pedirem para você assinar uma petição ambiental…", "opciones": {
            "ECO": "Assino se proteger ecossistemas ou espécies.",
            "ANT": "Assino se beneficiar diretamente a minha comunidade.",
            "TEC": "Assino se propuser soluções técnicas viáveis.",
            "ACT": "Assino, divulgo e participo das ações.",
            "APA": "Não costumo assinar."}},
        {"texto": "Sobre desenvolvimento econômico e meio ambiente, você acredita que…", "opciones": {
            "ECO": "Há limites naturais que a economia não deve ultrapassar.",
            "ANT": "O bem-estar humano é prioridade, usando a natureza de forma sustentável.",
            "TEC": "São compatíveis graças à tecnologia.",
            "ACT": "É necessária uma mudança de modelo impulsionada pela sociedade.",
            "APA": "O desenvolvimento é o que importa; o meio ambiente é secundário."}},
        {"texto": "Na sua alimentação…", "opciones": {
            "ECO": "Prefiro alimentos produzidos com respeito à natureza e aos animais.",
            "ANT": "Escolho o mais saudável para mim e minha família.",
            "TEC": "Tenho interesse por alimentos inovadores (hidroponia, proteínas alternativas).",
            "ACT": "Compro de produtores locais e apoio feiras ou hortas comunitárias.",
            "APA": "Como qualquer coisa, sem pensar no seu impacto."}},
        {"texto": "O que motiva você a cuidar do meio ambiente?", "opciones": {
            "ECO": "O respeito e a conexão com a natureza.",
            "ANT": "Garantir o bem-estar das pessoas e das futuras gerações.",
            "TEC": "A curiosidade por encontrar soluções eficientes.",
            "ACT": "Meu senso de justiça e compromisso social.",
            "APA": "Quase nada me motiva."}},
        {"texto": "Com qual frase você mais se identifica?", "opciones": {
            "ECO": "«Somos parte da natureza, não seus donos».",
            "ANT": "«Cuidar do planeta é cuidar de nós mesmos».",
            "TEC": "«A ciência e a tecnologia vão salvar o planeta».",
            "ACT": "«A mudança começa quando agimos juntos».",
            "APA": "«O meio ambiente não muda nada na minha vida»."}},
    ],
}

REFERENCIAS = """
- Chuliá, E. (1995). La conciencia medioambiental de los españoles en los noventa. *ASP Research Paper*, 12(b).
- Gomera, A. (2008). La conciencia ambiental como herramienta para la educación ambiental. *Universidad de Córdoba*.
- Naess, A. (1973). The shallow and the deep, long-range ecology movement. *Inquiry*, 16(1–4), 95–100.
- O'Riordan, T. (1981). *Environmentalism* (2nd ed.). Pion.
- Stern, P. C. (2000). Toward a coherent theory of environmentally significant behavior. *Journal of Social Issues*, 56(3), 407–424.
- Thompson, S. C. G., & Barton, M. A. (1994). Ecocentric and anthropocentric attitudes toward the environment. *Journal of Environmental Psychology*, 14(2), 149–157.
"""

# ---------------------------------------------------------------------------
# TEXTOS DE LA INTERFAZ / TEXTOS DA INTERFACE
# ---------------------------------------------------------------------------
UI = {
    "es": {
        "page_title": "Test de Conciencia Ambiental",
        "idioma": "🌐 Idioma",
        "sidebar_titulo": "🌎 Conciencia Ambiental",
        "navegacion": "Navegación",
        "pag_inicio": "🏠 Inicio",
        "pag_test": "📝 Test",
        "pag_resultados": "📊 Resultados",
        "pag_tipos": "📚 Tipos de conciencia",
        "pag_grupo": "👥 Registro grupal",
        "sidebar_info": "Test de {n} preguntas de elección única. Cada respuesta suma a uno de los 5 tipos; el resultado se expresa en porcentajes que suman 100 %.",
        "ultimo": "Último resultado: {}",
        # Inicio
        "inicio_titulo": "🌎 Test de Tipos de Conciencia Ambiental",
        "inicio_intro": (
            "La **conciencia ambiental** es el conjunto de creencias, valores, emociones y "
            "conductas que una persona tiene frente al ambiente. No todas las personas la "
            "viven igual: unas protegen la naturaleza por su valor propio, otras por el "
            "bienestar humano, otras confían en la tecnología, otras pasan a la acción y "
            "otras se muestran indiferentes.\n\n"
            "Este test identifica **qué combinación de tipos** describe mejor tu manera de "
            "relacionarte con el ambiente, expresada en **porcentajes que suman 100 %**."
        ),
        "como_funciona": "¿Cómo funciona?",
        "pasos": (
            "1. Responde las **{n} preguntas**; en cada una elige la opción con la que más te identifiques.\n"
            "2. Cada opción corresponde a un tipo de conciencia ambiental (el orden de las opciones se mezcla).\n"
            "3. Cada respuesta vale **{v} %**; al final verás tu perfil en porcentajes.\n"
            "4. Revisa tus gráficos, el tipo dominante, sus características y recomendaciones.\n"
            "5. Descarga tu informe en HTML o CSV y, si trabajas con un grupo, revisa el **Registro grupal**."
        ),
        "comenzar": "Comenzar el test ➜",
        "aviso": (
            "Test orientativo con fines educativos, basado en las tipologías de Thompson y Barton (1994), "
            "O'Riordan (1981) y Stern (2000). No sustituye a un instrumento psicométrico validado."
        ),
        # Test
        "test_titulo": "📝 Test de conciencia ambiental",
        "test_caption": "Elige en cada pregunta la opción que mejor te represente. No hay respuestas correctas ni incorrectas.",
        "datos": "👤 Datos del participante (opcional)",
        "nombre": "Nombre",
        "edad": "Edad",
        "ocupacion": "Ocupación / grado",
        "ph_nombre": "Participante",
        "ph_ocupacion": "Estudiante, docente…",
        "participante": "Participante",
        "avance": "Avance: {a} de {n} preguntas",
        "pregunta": "Pregunta {}",
        "ver_resultados": "✅ Ver mis resultados",
        "reiniciar": "🔄 Reiniciar test",
        "faltan": "Faltan responder las preguntas: {}",
        # Resultados
        "res_titulo": "📊 Resultados de {}",
        "res_vacio_titulo": "📊 Resultados",
        "res_vacio": "Aún no has completado el test.",
        "ir_test": "Ir al test ➜",
        "res_meta": "Fecha: {f} · Edad: {e} · Ocupación: {o}",
        "tu_tipo": "Tu tipo de conciencia ambiental dominante es",
        "m_dom": "Tipo dominante",
        "m_seg": "Segundo tipo",
        "m_indice": "Índice de compromiso",
        "m_perfil": "Tipo de perfil",
        "indice_nota": "Índice de compromiso ambiental = 100 % − porcentaje Apático/Indiferente.",
        "tabla_titulo": "📋 Tabla de resultados",
        "col_tipo": "Tipo",
        "col_n": "N.º de respuestas",
        "col_pct": "Porcentaje (%)",
        "total": "Total",
        "caract_dom": "Características de tu tipo dominante: {}",
        "lbl_caract": "Características",
        "lbl_fort": "Fortalezas",
        "lbl_mejorar": "Aspectos a mejorar",
        "lbl_recom": "Recomendaciones",
        "recom_para_ti": "Recomendaciones para ti",
        "otros_tipos": "🔎 Tus otros tipos",
        "ver_respuestas": "🧾 Ver mis respuestas",
        "col_num": "N.º",
        "col_preg": "Pregunta",
        "col_resp": "Respuesta",
        "descargas": "⬇️ Descargas",
        "dl_html": "📄 Informe completo (HTML)",
        "dl_csv": "📊 Resultados (CSV)",
        "otra_vez": "🔄 Hacer el test otra vez",
        "archivo_informe": "informe_conciencia_ambiental",
        "archivo_resultados": "resultados",
        # Perfil e índice
        "perfil_marcado": "Perfil marcado",
        "perfil_mixto": "Perfil mixto",
        "perfil_predominante": "Perfil predominante",
        "txt_marcado": "Tu conciencia ambiental es claramente **{a}**: la mitad o más de tus respuestas apuntan a este tipo.",
        "txt_mixto": "Tienes un perfil **mixto** entre **{a}** y **{b}**, con pesos muy parecidos.",
        "txt_predominante": "Predomina el tipo **{a}**, con rasgos secundarios del tipo **{b}**.",
        "nivel_alto": "Alto",
        "nivel_medio": "Medio",
        "nivel_bajo": "Bajo",
        "nivel_muy_bajo": "Muy bajo",
        # Gráficos
        "g_dona": "Distribución de tu conciencia ambiental (100 %)",
        "g_barras": "Porcentaje por tipo",
        "g_radar": "Mapa radial del perfil",
        "g_indicador": "Índice de compromiso ambiental",
        "g_prom": "Perfil promedio del grupo (100 %)",
        "g_dom_count": "Cantidad de personas por tipo dominante",
        "g_x_dom": "Tipo dominante",
        "g_y_personas": "N.º de personas",
        "g_comp": "Comparación de perfiles por persona (cada barra suma 100 %)",
        # Tipos
        "tipos_titulo": "📚 Tipos de conciencia ambiental",
        "tipos_intro": "Conoce las características de los cinco tipos que mide este test.",
        "referencia": "Referencia: {}",
        "referencias": "Referencias",
        # Grupo
        "grupo_titulo": "👥 Registro grupal",
        "grupo_caption": (
            "Cada test completado en esta sesión se agrega aquí. Útil para aplicar el test "
            "a varias personas en un mismo equipo (aula, taller, empresa). Descarga el CSV "
            "antes de cerrar la página; puedes volver a cargarlo después para continuar."
        ),
        "cargar": "Cargar un registro previo (CSV descargado de esta app)",
        "cargados": "Se cargaron {} registros.",
        "error_csv": "No se pudo leer el archivo. Usa un CSV descargado de esta aplicación.",
        "grupo_vacio": "Todavía no hay resultados registrados en esta sesión.",
        "personas": "Personas evaluadas",
        "dl_grupo": "⬇️ Descargar registro grupal (CSV)",
        "borrar": "🗑️ Borrar registro de esta sesión",
        "archivo_grupo": "registro_grupal_conciencia_ambiental",
        # Columnas
        "c_fecha": "Fecha",
        "c_nombre": "Nombre",
        "c_edad": "Edad",
        "c_ocupacion": "Ocupación",
        "c_dominante": "Tipo dominante",
        "c_indice": "Índice de compromiso (%)",
        # Informe
        "inf_titulo": "🌎 Informe de Conciencia Ambiental",
        "inf_dominante": "Tipo dominante",
        "inf_resultados": "Resultados",
        "inf_graficos": "Gráficos",
        "inf_caract": "Características de cada tipo",
        "inf_indice": "Índice de compromiso ambiental",
        "footer": "🌱 Test de Tipos de Conciencia Ambiental · Herramienta educativa desarrollada con Streamlit.",
    },
    "pt": {
        "page_title": "Teste de Consciência Ambiental",
        "idioma": "🌐 Idioma",
        "sidebar_titulo": "🌎 Consciência Ambiental",
        "navegacion": "Navegação",
        "pag_inicio": "🏠 Início",
        "pag_test": "📝 Teste",
        "pag_resultados": "📊 Resultados",
        "pag_tipos": "📚 Tipos de consciência",
        "pag_grupo": "👥 Registro do grupo",
        "sidebar_info": "Teste de {n} perguntas de escolha única. Cada resposta soma a um dos 5 tipos; o resultado é expresso em porcentagens que somam 100 %.",
        "ultimo": "Último resultado: {}",
        # Início
        "inicio_titulo": "🌎 Teste de Tipos de Consciência Ambiental",
        "inicio_intro": (
            "A **consciência ambiental** é o conjunto de crenças, valores, emoções e "
            "comportamentos que uma pessoa tem em relação ao meio ambiente. Nem todas as "
            "pessoas a vivem da mesma forma: umas protegem a natureza por seu valor próprio, "
            "outras pelo bem-estar humano, outras confiam na tecnologia, outras partem para "
            "a ação e outras se mostram indiferentes.\n\n"
            "Este teste identifica **qual combinação de tipos** descreve melhor a sua forma "
            "de se relacionar com o meio ambiente, expressa em **porcentagens que somam 100 %**."
        ),
        "como_funciona": "Como funciona?",
        "pasos": (
            "1. Responda às **{n} perguntas**; em cada uma, escolha a opção com a qual você mais se identifica.\n"
            "2. Cada opção corresponde a um tipo de consciência ambiental (a ordem das opções é embaralhada).\n"
            "3. Cada resposta vale **{v} %**; no final você verá seu perfil em porcentagens.\n"
            "4. Confira seus gráficos, o tipo dominante, suas características e recomendações.\n"
            "5. Baixe seu relatório em HTML ou CSV e, se trabalhar com um grupo, veja o **Registro do grupo**."
        ),
        "comenzar": "Começar o teste ➜",
        "aviso": (
            "Teste orientativo com fins educacionais, baseado nas tipologias de Thompson e Barton (1994), "
            "O'Riordan (1981) e Stern (2000). Não substitui um instrumento psicométrico validado."
        ),
        # Teste
        "test_titulo": "📝 Teste de consciência ambiental",
        "test_caption": "Em cada pergunta, escolha a opção que melhor representa você. Não há respostas certas ou erradas.",
        "datos": "👤 Dados do participante (opcional)",
        "nombre": "Nome",
        "edad": "Idade",
        "ocupacion": "Ocupação / série",
        "ph_nombre": "Participante",
        "ph_ocupacion": "Estudante, professor(a)…",
        "participante": "Participante",
        "avance": "Progresso: {a} de {n} perguntas",
        "pregunta": "Pergunta {}",
        "ver_resultados": "✅ Ver meus resultados",
        "reiniciar": "🔄 Reiniciar teste",
        "faltan": "Faltam responder as perguntas: {}",
        # Resultados
        "res_titulo": "📊 Resultados de {}",
        "res_vacio_titulo": "📊 Resultados",
        "res_vacio": "Você ainda não completou o teste.",
        "ir_test": "Ir para o teste ➜",
        "res_meta": "Data: {f} · Idade: {e} · Ocupação: {o}",
        "tu_tipo": "Seu tipo de consciência ambiental dominante é",
        "m_dom": "Tipo dominante",
        "m_seg": "Segundo tipo",
        "m_indice": "Índice de compromisso",
        "m_perfil": "Tipo de perfil",
        "indice_nota": "Índice de compromisso ambiental = 100 % − porcentagem Apática/Indiferente.",
        "tabla_titulo": "📋 Tabela de resultados",
        "col_tipo": "Tipo",
        "col_n": "N.º de respostas",
        "col_pct": "Porcentagem (%)",
        "total": "Total",
        "caract_dom": "Características do seu tipo dominante: {}",
        "lbl_caract": "Características",
        "lbl_fort": "Pontos fortes",
        "lbl_mejorar": "Aspectos a melhorar",
        "lbl_recom": "Recomendações",
        "recom_para_ti": "Recomendações para você",
        "otros_tipos": "🔎 Seus outros tipos",
        "ver_respuestas": "🧾 Ver minhas respostas",
        "col_num": "N.º",
        "col_preg": "Pergunta",
        "col_resp": "Resposta",
        "descargas": "⬇️ Downloads",
        "dl_html": "📄 Relatório completo (HTML)",
        "dl_csv": "📊 Resultados (CSV)",
        "otra_vez": "🔄 Fazer o teste novamente",
        "archivo_informe": "relatorio_consciencia_ambiental",
        "archivo_resultados": "resultados",
        # Perfil e índice
        "perfil_marcado": "Perfil marcante",
        "perfil_mixto": "Perfil misto",
        "perfil_predominante": "Perfil predominante",
        "txt_marcado": "Sua consciência ambiental é claramente **{a}**: metade ou mais das suas respostas apontam para este tipo.",
        "txt_mixto": "Você tem um perfil **misto** entre **{a}** e **{b}**, com pesos muito parecidos.",
        "txt_predominante": "Predomina o tipo **{a}**, com traços secundários do tipo **{b}**.",
        "nivel_alto": "Alto",
        "nivel_medio": "Médio",
        "nivel_bajo": "Baixo",
        "nivel_muy_bajo": "Muito baixo",
        # Gráficos
        "g_dona": "Distribuição da sua consciência ambiental (100 %)",
        "g_barras": "Porcentagem por tipo",
        "g_radar": "Mapa radial do perfil",
        "g_indicador": "Índice de compromisso ambiental",
        "g_prom": "Perfil médio do grupo (100 %)",
        "g_dom_count": "Quantidade de pessoas por tipo dominante",
        "g_x_dom": "Tipo dominante",
        "g_y_personas": "N.º de pessoas",
        "g_comp": "Comparação de perfis por pessoa (cada barra soma 100 %)",
        # Tipos
        "tipos_titulo": "📚 Tipos de consciência ambiental",
        "tipos_intro": "Conheça as características dos cinco tipos que este teste mede.",
        "referencia": "Referência: {}",
        "referencias": "Referências",
        # Grupo
        "grupo_titulo": "👥 Registro do grupo",
        "grupo_caption": (
            "Cada teste concluído nesta sessão é adicionado aqui. Útil para aplicar o teste "
            "a várias pessoas no mesmo dispositivo (sala de aula, oficina, empresa). Baixe o CSV "
            "antes de fechar a página; você pode carregá-lo depois para continuar."
        ),
        "cargar": "Carregar um registro anterior (CSV baixado deste aplicativo)",
        "cargados": "Foram carregados {} registros.",
        "error_csv": "Não foi possível ler o arquivo. Use um CSV baixado deste aplicativo.",
        "grupo_vacio": "Ainda não há resultados registrados nesta sessão.",
        "personas": "Pessoas avaliadas",
        "dl_grupo": "⬇️ Baixar registro do grupo (CSV)",
        "borrar": "🗑️ Apagar registro desta sessão",
        "archivo_grupo": "registro_grupo_consciencia_ambiental",
        # Colunas
        "c_fecha": "Data",
        "c_nombre": "Nome",
        "c_edad": "Idade",
        "c_ocupacion": "Ocupação",
        "c_dominante": "Tipo dominante",
        "c_indice": "Índice de compromisso (%)",
        # Relatório
        "inf_titulo": "🌎 Relatório de Consciência Ambiental",
        "inf_dominante": "Tipo dominante",
        "inf_resultados": "Resultados",
        "inf_graficos": "Gráficos",
        "inf_caract": "Características de cada tipo",
        "inf_indice": "Índice de compromisso ambiental",
        "footer": "🌱 Teste de Tipos de Consciência Ambiental · Ferramenta educacional desenvolvida com Streamlit.",
    },
}
