# Maqueta: funcionamiento, decisiones técnicas y siguientes pasos

> **Cómo usar este esqueleto:** en cada apartado escribe tu texto donde pone ✍️. Debajo tienes los **datos que
> conviene cubrir**: son recordatorios, no texto para copiar. Bórralos cuando termines cada apartado.

## 1. Qué es y para quién
Es una página web de presupuestación de reformas y arreglos del hogar. Está ejemplificada con fontanería, pero puede
abarcar casi todas las especialidades relacionadas con las reformas del hogar (en la maqueta se ha probado con
fontanería; ampliarlo a otros oficios es un siguiente paso). En general, está pensada para cualquier tipo de empresa o
autónomo con un mínimo nivel de demanda, para ganar eficiencia en su tiempo, ya que reduce el tiempo estimado de un
presupuesto de 24-48 horas a unos escasos minutos.

## 2. Cómo funciona (recorrido principal)
El usuario entra en la página web y rellena, apartado por apartado, los criterios que cumple para valorar su reforma:
en este caso puede poner una descripción, vídeos y fotos. Una vez seleccione qué información posee, empieza a rellenar
apartado por apartado. También ha de seleccionar en qué horario quiere la reforma, ya que hará variar el precio. Una
vez hecho, la IA analiza la información y elige qué trabajos y piezas hacen falta de una base de datos de partidas (con
sus precios), y cuántas horas de trabajo extra. Después, la web calcula el precio con la tarifa del profesional: un
mínimo y un máximo, sin IVA y con IVA. Por último, le entrega el presupuesto en pantalla y en un PDF.


## 3. Estado real (funciona · simulado · pendiente)
**Funciona:** en la maqueta está puesto a punto el funcionamiento de la página web de presupuestos en local: está
montada en la máquina virtual con Docker, Gunicorn y Nginx, y se abre desde el PC en `presupuestos.abaco.test`. Se
puede realizar el recorrido completo de los presupuestos, eligiendo franjas horarias y diversos métodos para explicar
su problema, el análisis de la IA y el cálculo del rango de precios con y sin IVA, y la página «Mi tarifa» para
ajustar sus precios y los datos de la empresa.

**Con datos de ejemplo:**
- 5 de las 18 partidas (inodoro, sifón, desatasco, fuga y desplazamiento); las otras 13 son del generador de precios de CYPE.
- La tarifa (25,52 €/h, la referencia de CYPE) y sus recargos por franja horaria.
- Los datos de la empresa que aparecen en el PDF, que son ficticios.
- Los 3 casos de la prueba de precisión, con precios de una página pública y no de un fontanero.

**Simulado:** no hay nada simulado: la IA es real (plan gratuito de Gemini) y todas las conexiones funcionan. Los
casos de prueba son de ejemplo, aunque realistas, porque usan precios de mercado de una página pública.

**Pendiente:**
- El cobro por suscripción y por uso único.
- Una versión en WhatsApp para gestionarlo con un chatbot.
- La parte para particulares.
- Admitir vídeos largos con audio.
- HTTPS.
- Cuentas de usuario: que cada autónomo entre con su contraseña y tenga su propia tarifa, sus datos de empresa y sus
  presupuestos.
- Probar la precisión con casos reales de un fontanero.



## 4. Decisiones técnicas y por qué
✍️

<!-- Datos a cubrir (una línea de "qué" y otra de "por qué" en cada una):
- Python + Flask: sencillo, fácil de explicar y de modificar.
- Gemini (plan gratuito) en la maqueta: acepta imágenes, vídeo y texto y es gratis (la guía pide maqueta gratuita).
  Modelos gemini-3.5-flash-lite y, de reserva, gemini-3.5-flash, porque el plan gratuito a veces da 503/504.
- En la versión comercial, Claude Sonnet 5.5: sus condiciones comerciales dicen que no entrena con datos de clientes
  (si no, Gemini de pago). Claude no acepta vídeo: se enviarían fotogramas.
- La IA solo elige partidas, cantidades y horas; el precio lo calcula el código → el importe no depende de que la IA
  sume bien y siempre usa la tarifa del autónomo.
- Cada partida separa material y mano de obra → el recargo de horario se aplica solo a la mano de obra y no se cobra
  dos veces (error detectado: la IA sumaba horas que ya iban dentro de las partidas).
- Partidas del generador de precios de CYPE (gratis, con registro) + tarifa editable por cada autónomo.
- PDF con fpdf2 (Python puro, sin instalar nada más en el contenedor).
- Docker + Gunicorn + Nginx en la VM, como en el laboratorio: puerto solo en 127.0.0.1:3021, Nginx delante
  (client_max_body_size 60 MB para fotos y vídeo, 300 s de espera por la IA), volúmenes para datos y subidas,
  restart unless-stopped, clave fuera del código (.env, no se sube a Git), SECRET_KEY para varios procesos.
- Vídeo solo MP4/MOV: su duración se lee del propio archivo (caja "mvhd") sin instalar programas extra.
-->

## 5. Comprobaciones, errores y límites
✍️ (resume y enlaza a [PRUEBAS.md](../maqueta/PRUEBAS.md))

<!-- Datos a cubrir:
- 13 pruebas automáticas OK; pruebas manuales OK (evidencias 03-08).
- Tiempo: 0,5 min en la prueba desde la VM; 5-23 s de IA en los casos → cumple < 15 min.
- Precisión: 1 de 3 casos dentro del ±10 % (C3 −1,4 %; C1 −24,1 %, IVA dudoso; C2 +30,5 %, la IA suma horas a un
  desatasco). Casos provisionales de fuente pública, no reales.
- Límites: precisión depende de la tarifa; plan gratuito a veces saturado; HTTP sin cifrar; fotos no salen en el PDF;
  respuestas de la IA pueden variar; solo MP4/MOV.
- Errores durante el desarrollo: modelo gemini-2.5-flash ya no disponible; mano de obra duplicada (corregido);
  puerto 3021 en el PC por el .env (corregido); comandos de la VM ejecutados en el PC; clave visible en una captura
  (cambiada y borrada).
-->

## 6. Recursos y costes: maqueta frente a producto
✍️

<!-- Datos a cubrir (los detalles y fuentes están en 01-investigacion.md, apartado 4):
- Maqueta: 0 € (Gemini gratis, CYPE gratis, VM en VirtualBox).
- Producto: Claude Sonnet ~0,08 $ por presupuesto (estimación); Hetzner CX23 ~5,49-5,99 €/mes + IVA; Stripe 1,5 % +
  0,25 € por cobro; CYPE licencia por revisar; mantenimiento 30 h/mes (al escalar 12-15 €/h ≈ 360-450 €/mes);
  dominio y certificado HTTPS (Let's Encrypt es gratis).
- Ingresos: 35 €/mes o 5,99 € por uso.
-->

## 7. Siguientes pasos para convertirlo en producto
✍️ (la guía pide qué falta, qué recursos requiere y cuánto trabajo estimas, con tus supuestos)

<!-- Datos a cubrir (los tiempos son tuyos; pon tus estimaciones y márcalas como tales):
- Validar con fontaneros reales: casos reales, precios, disposición a pagar.
- Mejorar la precisión: corregir las horas extra en trabajos con mano de obra incluida; más partidas; probar con más casos.
- Cuentas de usuario (cada autónomo con su tarifa y sus presupuestos), HTTPS y dominio, copias de seguridad.
- Cobro con Stripe (suscripción y pago por uso).
- Cumplimiento legal: contratos de encargo del tratamiento (RGPD), aviso legal y cookies (LSSI), aviso de IA (art. 50).
- Ampliaciones: WhatsApp, otros oficios, particulares, vídeo con audio, fotos en el PDF.
-->
