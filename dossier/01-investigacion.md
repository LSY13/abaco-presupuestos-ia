# Investigación y elección de idea

> **Cómo se ha hecho este documento:** la idea A es propia. Las ideas B y C las propuso Claude (IA) en una
> conversación del 17 nov 2026. Claude también hizo la búsqueda de fuentes y las notas de comparación. La
> decisión (elegida / descartadas y su motivo) la toma el autor.
> Fuentes consultadas el 17 nov 2026. Precios de terceros: confirmar en la web oficial antes de usarlos.

## 1. Ideas

### Idea A · Asistente de IA para diagnosticar averías de coches (para talleres)
| | |
|---|---|
| Problema | Diagnosticar una avería lleva tiempo; un diagnóstico equivocado acaba en piezas cambiadas de más y clientes que vuelven |
| Tipo de empresa | Talleres mecánicos, sobre todo pequeños e independientes |
| Quién lo usaría | El mecánico (y quizá el recepcionista al recoger el coche) |
| Quién pagaría | El dueño del taller o una cadena de talleres |
| Tipo de solución | Aplicación, web o chat con IA: síntomas, imágenes, vídeos y sonidos → posibles causas |
| De dónde sale | Idea propia |

**Contraste con la realidad**
| Solución existente | Qué hace | Precio | Límites o dificultades | Fuente | Fecha |
|---|---|---|---|---|---|
| WrenchLane | Diagnóstico con IA para talleres: síntomas por texto o voz, códigos leídos desde foto del equipo de diagnosis, matrícula o VIN, boletines técnicos (TSB) | Gratis: 1 diagnóstico/día · One: 24,99 $/mes · Small (11 usuarios): 99,99 $/mes · Large: 249,99 $/mes | No menciona análisis de sonido ni conexión directa OBD | [App Store](https://apps.apple.com/app/id6759330907) | 17 nov 2026 |
| MechNostic | Asistente de diagnóstico con IA para mecánicos profesionales (averías intermitentes, síntomas) | No consultado | No menciona fotos ni audio | [App Store](https://apps.apple.com/ca/app/mechnostic/id6757718278) | 17 nov 2026 |
| FabuCar.AI | IA de una comunidad alemana de profesionales del automóvil, para talleres y aficionados | No consultado | Mercado alemán | [fabucar.de](https://ai.dev.fabucar.de/en) | 17 nov 2026 |
| AutoDiag AI Mechanic · Fix Yo Lemon | Diagnóstico con texto, fotos y grabación del ruido del motor | No consultado | Dirigidas a conductores, no a talleres | [AutoDiag](https://apps.apple.com/app/id6761052699) · [Fix Yo Lemon](https://apps.apple.com/us/app/id6761193091) | 17 nov 2026 |
| Autodata / HaynesPro | Bases de datos técnicas para talleres (procedimientos, esquemas, mantenimiento) | Aprox. 55-77 £/mes el plan básico y hasta ~132 £/mes con diagnosis (cifras de un revendedor competidor) | Precio oficial en euros no publicado; pedir presupuesto | [WorkshopData (blog)](https://www.workshopdata.pro/es/blog/haynespro-pricing-ai-premium-2026) | 17 nov 2026 |

Qué mejora aportaría frente a lo que existe: la capacidad de analizar vídeos y sonidos, lo que multiplicaría la
capacidad de los talleres para obtener resoluciones rápidas y para gestionar la clientela.

| Hechos (con fuente) | Hipótesis (sin comprobar) |
|---|---|
| Ya hay al menos una herramienta de diagnóstico con IA para talleres con precios públicos (WrenchLane, desde 24,99 $/mes) | Los talleres españoles pagarían por una herramienta así |
| Las apps con análisis de sonido revisadas son para conductores | El análisis de sonido de la IA es lo bastante fiable para un uso profesional |
| Los talleres ya pagan suscripciones mensuales de datos técnicos (Autodata, HaynesPro) | Hay datos de averías reales disponibles para que la IA acierte |

Norma relacionada: no identificada.

### Idea B · "El informático de guardia" para pymes
| | |
|---|---|
| Problema | Las pymes sin informático no saben si su web está caída ni si sus copias de seguridad sirven hasta que hay un desastre |
| Tipo de empresa | Pymes sin departamento técnico: gestorías, clínicas, tiendas con web |
| Quién lo usaría | El dueño o el responsable de la oficina (recibe avisos e informes) |
| Quién pagaría | El dueño de la pyme, con cuota mensual |
| Tipo de solución | Servicio gestionado: vigilancia de webs y servidores, copias con prueba de restauración, avisos por WhatsApp/Telegram, informe mensual en lenguaje no técnico |
| De dónde sale | Propuesta de Claude (IA), basada en lo hecho en el laboratorio de servidores |

**Contraste con la realidad**
| Solución existente | Qué hace | Precio | Límites o dificultades | Fuente | Fecha |
|---|---|---|---|---|---|
| UptimeRobot | Vigila si una web responde y avisa | Gratis 50 monitores cada 5 min (uso no comercial según una fuente) · Solo ~12 $/mes · Team ~39 $/mes (cifras de terceros, discrepan) | Solo vigila; no hace copias ni las restaura; el cliente lo tiene que configurar | [uptimerobot.com/pricing](https://uptimerobot.com/pricing.md) · [Toolradar](https://toolradar.com/tools/uptimerobot/pricing) | 17 nov 2026 |
| Telefónica "Tu Gestor Tecnológico" | Soporte y seguridad para pymes con cuota mensual | Cuota no publicada en las fuentes | Competidor grande con marca | [Emprendedores](https://emprendedores.es/ayudas/tu-gestor-tecnologico-el-aliado-que-las-pymes-esperaban/) | 17 nov 2026 |
| Empresas de mantenimiento informático locales | Soporte, copias, monitorización, a veces por bono de horas | Sin tarifas publicadas; se cobra por equipo o por usuario | Mucha oferta; presupuestos a medida | [asest.es](https://asest.es/story/monitorizacion-y-soporte-it-para-pymes/) · [NinjaOne](https://www.ninjaone.com/es/blog/precios-copias-seguridad-pequenas-empresas/) | 17 nov 2026 |

Qué mejora aportaría frente a lo que existe: una prueba de restauración mensual y un informe sencillo, para que las
empresas sepan qué pasa con sus sistemas electrónicos y haya más seguridad en ellos.

| Hechos (con fuente) | Hipótesis (sin comprobar) |
|---|---|
| Existen herramientas de vigilancia baratas o gratuitas, pero solo vigilan | Las pymes valoran pagar por la "prueba de restauración" como garantía |
| Hay operadores y empresas locales que ofrecen soporte por cuota | Se puede competir en precio con empresas locales |
| El precio del sector depende de equipos, almacenamiento y frecuencia de copia | Un servicio así se puede gestionar para muchas pymes con poco tiempo por cliente |

Norma relacionada: protección de datos (RGPD) en las copias de los clientes · estado y obligaciones por verificar.

### Idea C · Consultor de presupuestos con IA para oficios (reformas, fontanería, electricidad)
| | |
|---|---|
| Problema | Los autónomos de oficios pierden horas haciendo presupuestos fuera de su jornada, y quien contesta antes suele quedarse el trabajo |
| Tipo de empresa | Autónomos y pequeñas empresas de reformas y oficios |
| Quién lo usaría | El profesional, desde la obra con el móvil |
| Quién pagaría | El autónomo o la pequeña empresa, con cuota mensual |
| Tipo de solución | Aplicación con IA: fotos, vídeo corto (sin audio) y texto desde la obra → borrador de presupuesto con partidas y materiales, que el profesional revisa y envía |
| De dónde sale | Propuesta de Claude (IA) en la conversación del 17 nov 2026 |

**Contraste con la realidad**
| Solución existente | Qué hace | Precio | Límites o dificultades | Fuente | Fecha |
|---|---|---|---|---|---|
| Motor de Presupuestos (Cuito Digital) | Presupuestos de obra con IA a partir de voz o texto, para autónomos y reformistas en España | Desde 39 € (la fuente no aclara si es mensual); prueba gratuita | No menciona análisis de fotos | [Capterra](https://www.capterra.es/software/1098825/Motor-de-Presupuestos) | 17 nov 2026 |
| GremIA | Presupuestos con IA y partes con fotos desde el móvil, para empresas de reformas de 8 a 30 trabajadores | Desde 99 € (periodicidad no indicada) | Dirigido a empresas medianas, no a autónomos | [Capterra](https://www.capterra.es/software/1321900/GremIA) | 17 nov 2026 |
| STEL Order · Kubysoft | Gestión, presupuestos y facturación para autónomos y pymes de obra | STEL Order desde 0 €/mes · Kubysoft desde 49 €/mes (según comparativas) | Presupuestos manuales, sin IA a partir de fotos | [STEL Order](https://www.stelorder.com/blog/mejores-programas-presupuestos-de-obra/) · [Hackceleration](https://hackceleration.com/es/labs/mejor/programa-presupuestos-autonomos) | 17 nov 2026 |
| Handoff (EE. UU.) | Presupuestos con IA para reformistas residenciales | Desde ~149 $/mes (2 usuarios) hasta 299-899 $/mes (cifras de terceros, discrepan) | Mercado estadounidense; en inglés | [Software Advice](https://www.softwareadvice.com/product/525070-Handoff/) · [GetApp](https://www.getapp.com/construction-software/a/handoff/) | 17 nov 2026 |
| Tradify | Presupuestos, trabajos y facturas para oficios | Desde 47 $/usuario/mes | Sin IA para generar el presupuesto; cobra por usuario | [Toolradar](https://toolradar.com/tools/tradify/pricing) | 17 nov 2026 |

Qué mejora aportaría: será una herramienta que funcione con imágenes, vídeos cortos y texto. Los vídeos serán de
5 segundos como mucho y no se analizará su audio, lo que limita bastante el gasto de tokens. Analizará el valor de
las herramientas, cuánto tiempo cuesta solucionar la consulta y el valor del tiempo del profesional dependiendo del
horario en que se haga el trabajo. Además de la suscripción, se podrá pagar por uso, como alternativa para los
autónomos o las empresas más pequeñas que prefieran hacer un uso puntual de la herramienta en vez de tenerla
siempre disponible.

Proyecto futuro (fuera de la maqueta):
- Una herramienta para particulares que reúna guías de cómo hacer ciertos arreglos de forma casera, las
  herramientas y demás cosas que se necesiten para arreglarlo uno mismo, con pago por uso.
- Ampliar la duración posible de los vídeos y analizar también su audio.

| Hechos (con fuente) | Hipótesis (sin comprobar) |
|---|---|
| Ya hay en España al menos un producto de presupuestos con IA por voz o texto para autónomos (Motor de Presupuestos, desde 39 €) | Los autónomos tardan mucho en hacer presupuestos y lo pagarían por ahorrarlo |
| En EE. UU. hay productos de presupuestos con IA para reformistas por 149 $/mes o más (Handoff) | La IA puede estimar partidas y materiales a partir de fotos con precisión suficiente |
| Las herramientas de gestión para oficios cobran 0-61 $/usuario/mes | Contestar antes con el presupuesto aumenta los trabajos ganados |

Normas relacionadas: ver el apartado 6.

## 2. Comparación (mismos criterios para todas)

Notas de Claude a partir de las fuentes. La fila "Decisión" es del autor.

| Criterio | Idea A · Diagnóstico IA | Idea B · Informático de guardia | Idea C · Presupuestos oficios |
|---|---|---|---|
| Utilidad | Alta si acierta; el error tiene coste para el taller | Media-alta; el valor se nota cuando hay un desastre | Media-alta; ahorra horas y ayuda a ganar trabajos |
| Evidencias | Competidor con precios públicos (WrenchLane) indica que hay mercado | Mucha oferta de soporte indica demanda | Competidores en España (Motor de Presupuestos) y EE. UU. (Handoff) indican mercado |
| Posibilidad de cobro | Suscripción mensual; referencia 25-250 $/mes | Cuota mensual por empresa | Suscripción mensual; referencia 39-149 €/$ al mes |
| Recursos necesarios | IA multimodal y, sobre todo, datos de averías reales | Servidores, scripts de vigilancia y copias (conocidos del laboratorio) | IA con imágenes y una base de precios de partidas y materiales |
| Viabilidad de una maqueta a corto plazo | Media: maqueta posible con texto e imágenes; sonido más difícil | Alta: se parece a lo ya construido | Media-alta: maqueta con un solo oficio y precios de ejemplo |
| **Decisión** (elegida / descartada) | Descartada | Descartada | **Elegida** |

## 3. Descartes

| Idea | Motivo del descarte |
|---|---|
| A · Diagnóstico de averías con IA | El gasto de tokens al analizar vídeos y audios puede ser excesivo (hipótesis por verificar con los precios de la API). Puede ser viable como gran proyecto, e incluso se podría llegar a vender a multinacionales, pero crearlo supone un gran esfuerzo y dinero, y escalarlo todavía más. Es más viable el proyecto de los presupuestos, que se ajusta más en tiempo y dinero. |
| B · Informático de guardia | Está muy ofertada en el mercado, así que será difícil crear unos estándares mejores que los establecidos con los que atraer clientela. |

## 4. Idea elegida y justificación

**Por qué merece construirse:** porque es una solución rentable para pequeños negocios que desempeñan tareas
atemporales (trabajos que seguirán siendo necesarios aunque pase el tiempo), y expandible a cualquier sitio: se
haría un nuevo estudio de mercado en la zona donde se piense implementar y ponerla a funcionar.

**Qué mejora comprobaré:** minimizar el tiempo de espera para tener un presupuesto fiable y claro, con un precio
definitivo o con un máximo y un mínimo asegurados. El rango podrá cambiar si cambian las condiciones del trabajo,
por ejemplo si hay menos o más trabajo del que se solicitó.
- Situación actual: para trabajos estándar o instalaciones medianas (cambiar un termo eléctrico, sustituir tramos
  de tubería), pueden tardar entre 24 y 48 horas en pasar la cifra definitiva si tienen que calcular materiales
  específicos. Fuente: [appfreeday.es](https://appfreeday.es/blog/cuanto-cuesta-un-fontanero), consultada el
  19 nov 2026.
- Con la herramienta: objetivo de menos de 15 minutos, frente a las 24-48 horas actuales (se medirá con la maqueta).

**A qué clientes se ofrecería:** pequeñas empresas, pymes o autónomos con alta demanda de presupuestos.

**Cómo se cobraría:** suscripción de unos 35 € al mes, o pago por uso de 5,99 € por sesión (IVA incluido en los dos).

**Costes aproximados** (marcar cada estimación y su supuesto)

Maqueta (gratis o en local):
| Concepto | Coste | ¿Estimación? | Supuesto |
|---|---|---|---|
| IA: Gemini, plan gratuito ([precios](https://ai.google.dev/gemini-api/docs/pricing), consultado 19 nov 2026) | 0 € | No | Acepta imágenes, vídeo y texto, que es la función que necesitamos. Límites de uso del plan gratuito por comprobar; solo datos de ejemplo |
| Precios de partidas: generador de precios de CYPE ([web](https://www.generadordeprecios.info/obra_nueva/index.html), consultado 19 nov 2026) | 0 € | No | Consulta gratuita con registro. Cada autónomo podrá rellenar o cambiar los precios que necesite. Condiciones de uso comercial por revisar |
| Servidor: máquina virtual en VirtualBox | 0 € | No | Se ejecuta en local |

Versión comercial:
| Concepto | Coste | ¿Estimación? | Supuesto |
|---|---|---|---|
| IA: Claude ([precios y tokens de imagen](https://platform.claude.com/docs/en/build-with-claude/vision), consultado 19 nov 2026) | ~0,08 $ por presupuesto con Claude Sonnet 5.5 (modelo intermedio) | Sí | 4 fotos + 5 fotogramas del vídeo (Claude no acepta vídeo) reducidos a ~1000 px, ~15.000 tokens de entrada y ~5.000 de salida. Se usa Claude porque sus [condiciones comerciales](https://www.anthropic.com/legal/commercial-terms) dicen que no entrena con el contenido de los clientes; si no fuera así, Gemini de pago |
| Alojamiento: servidor Hetzner CX23 | ~5,49-5,99 €/mes + IVA | Sí | Precio de fuentes de terceros tras la subida de junio de 2026 ([Better Stack](https://betterstack.com/community/guides/web-servers/hetzner-cloud-review/)); confirmar en hetzner.com |
| Pasarela de pago: Stripe ([tarifas](https://stripe.com/es/pricing), consultado 19 nov 2026) | 1,5 % + 0,25 € por cobro (≈0,34 € por uso de 5,99 €; ≈0,78 € por suscripción de 35 €) | No | Tarjetas europeas estándar; confirmar en la web oficial |
| Precios de partidas: CYPE | Licencia por revisar | Sí | Se mantiene, salvo para el autónomo que cree su propio registro de precios |
| Mantenimiento | 30 h/mes; al escalar, delegado a un profesional a 12-15 €/h (≈360-450 €/mes) | Sí | Al principio lo hace el autor. Referencia: el SMI de 2026 son 17.094 € brutos al año ([Fieldfisher](https://www.fieldfisher.com/es-es/locations/espana/actualidad/salario-minimo-interprofesional-2026)), ~9,40 €/h, más ~30 % de Seguridad Social a cargo de la empresa |

## 5. Definición del proyecto

| | |
|---|---|
| Cliente | Autónomos y pequeñas empresas de fontanería con alta demanda de presupuestos |
| Usuario | El profesional |
| Alcance de la maqueta (qué entra) | Página web para fontanería: fotos, vídeos de 5 segundos como máximo (sin audio), texto, rango de precio mínimo-máximo, precios editables y precio de la hora estipulado por cada autónomo; aviso de IA al entrar en la web y en el presupuesto (pantalla y PDF), para cumplir el art. 50 del Reglamento de IA |
| Fuera de alcance (para después) | Chatbot de WhatsApp; herramienta para particulares; vídeos más largos con análisis de audio; pago por uso (solo como modelo de cobro) |
| Recorrido principal: entrada → proceso → resultado | La web pregunta qué información hay (fotos, vídeo o solo descripción) → el usuario dice lo que tiene y la web se lo pide una cosa cada vez → recibe el presupuesto en pantalla y en PDF |
| Recursos que necesito | Gemini (plan gratuito), generador de precios de CYPE, máquina virtual |
| Cómo comprobaré que funciona (criterios) | Genera el presupuesto en menos de 15 minutos con un resultado fiable: un precio correcto con un margen del 10 % arriba o abajo (si el presupuesto real son 1.000 €, ni sube de 1.100 € ni baja de 900 €) |

## 6. Normas que afectan al proyecto

Comprobadas el 19 nov 2026. Las marcadas con * vienen de fuentes no oficiales: confirmar en BOE, AEPD o EUR-Lex.

| Norma | Estado | Por qué nos afecta | Qué hay que hacer | Fuente |
|---|---|---|---|---|
| RGPD (Reglamento UE 2016/679), art. 28 · encargado del tratamiento | Obligación vigente | Las fotos y vídeos son de casas de clientes y pueden mostrar datos personales | El autónomo es responsable y nosotros encargados: contrato de encargo con cada autónomo. La IA (Anthropic o Google) y Hetzner son subencargados: autorización por escrito del autónomo y contrato con cada proveedor. En la maqueta, solo datos de ejemplo | [AEPD, cláusulas de encargo](https://www.aepd.es/documento/clausulas-contratos-encargado-tratamiento.pdf) · [AEPD, guía cloud para clientes](https://www.aepd.es/documento/guia-cloud-clientes.pdf) |
| LSSI-CE (Ley 34/2002), art. 10 y 22.2 | Obligación vigente | Es una web con actividad económica | Aviso legal con datos del titular (nombre, NIF, domicilio, contacto) accesible desde todas las páginas; política de privacidad y de cookies separadas; consentimiento antes de instalar cookies no necesarias | [INCIBE, aviso legal](https://www.incibe.es/empresas/blog/aviso-legal-parte-importante-tu-web) · [Legiscope*](https://www.legiscope.com/blog/lssi-ce-ley-servicios-informacion.html) |
| Reglamento Europeo de IA (UE 2024/1689), art. 50 · transparencia | Obligación vigente desde el 2 ago 2026* | La herramienta usa IA para generar el presupuesto | Informar al usuario de que interactúa con una IA y que el presupuesto se ha generado con IA. Lo que aplaza el Reglamento Ómnibus Digital (UE 2026/1744*) son los sistemas de alto riesgo, que no es nuestro caso | [Adequa*](https://adequa.eu/en/el-reglamento-omnibus-digital-sobre-ia-ya-esta-en-vigor-asi-queda-el-calendario-de-obligaciones-del-reglamento-europeo-de-inteligencia-artificial/) · [EstratégicaMente*](https://estrategicamente.info/blog/ai-act-no-se-ha-aplazado-que-pasa-2-agosto-2026) |

## Anexo · Opinión de Claude (orientativa, no es la decisión)

- **A** es la más ambiciosa y la que más diferencia tendría con el análisis de sonido y vídeo, pero ya hay un
  competidor directo con precios bajos y depende de tener datos reales para acertar.
- **B** es la que mejor aprovecha lo ya aprendido y la más fácil de demostrar; su riesgo es la competencia local y
  diferenciarse solo por precio.
- **C** ahorra tiempo de forma muy visible y se puede empezar con un solo oficio; su riesgo es que ya hay un
  competidor español con IA por voz y texto, así que la diferencia tendría que estar en las fotos y en el precio.
