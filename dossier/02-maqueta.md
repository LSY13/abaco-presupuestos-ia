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
Decidí utilizar Gemini porque su plan gratuito ya acepta el análisis de fotos, vídeos y texto, y Claude Sonnet para la
versión final porque sus condiciones comerciales dicen que no usa los datos de los clientes para entrenar sus modelos;
si no, seguiría con Gemini.

Hice que la IA eligiera en qué partidas se basa el precio para no depender de los cálculos de la IA: un código calcula
el precio en base a las elecciones de la IA.

Las partidas de CYPE son fiables y gratis, y cada autónomo puede poner sus precios.

Elegimos Python porque con Flask se nos hace más sencillo y, con su poco código y fácil de entender, nos costará menos
aplicar soluciones.

Separamos el material de la mano de obra para que los recargos por horario no se apliquen también al precio de los
objetos y no haya dobles cobros.

Admitimos vídeos en MP4 y MOV porque, aparte de ser los más comunes en los móviles, llevan su duración escrita en el
archivo.

La web está montada en la VM con Docker, Gunicorn y Nginx, igual que en las prácticas anteriores: el contenedor solo
escucha dentro de la VM y Nginx recibe las visitas, y la clave de la IA está fuera del código.


## 5. Comprobaciones, errores y límites
Pasé 13 pruebas automáticas y todas salieron correctas. Cubren el recorrido completo, los formatos, un vídeo largo, el
cálculo, la opción «Mi tarifa», el PDF y los fallos de la IA. También hice pruebas manuales en el navegador y desde la
VM, que están documentadas en las evidencias 03 a 08. Los entornos DEV, PRUEBAS y ENSAYO no se tocaron. El detalle de
cada prueba, con lo esperado y lo obtenido, está en [PRUEBAS.md](../maqueta/PRUEBAS.md).

**Resultados**

El objetivo de tiempo, que era de menos de 15 minutos, se cumple de sobra. La prueba completa tardó medio minuto y la IA
responde en un tiempo de entre 5 y 23 segundos.

La precisión es el punto débil: de los 3 casos, solo 1 quedó dentro del margen de ±10 %.
- El presupuesto de la fuga acierta, con una desviación del −1,4 %.
- En el del termo hay un −24 %, pero la fuente no aclara si su precio incluye IVA.
- En el del desatasco hay un +30 %, porque la IA vuelve a sumar horas que ya estaban incluidas.

Además, los casos de referencia salen de una página pública, no de un fontanero real.

**Límites conocidos**
- La precisión depende de que cada autónomo introduzca sus precios reales.
- El plan gratuito de Gemini a veces se satura.
- La web funciona por HTTP, sin cifrar.
- Las fotos no aparecen en el PDF.
- La IA puede dar respuestas distintas con la misma entrada.

**Errores durante el desarrollo**

Durante el desarrollo surgieron problemas que se resolvieron. El modelo de Gemini previsto ya no estaba disponible, así
que cambié a otro. Detecté que la mano de obra se cobraba dos veces y lo corregí. Además, la clave de la IA quedó a la
vista en una captura, así que la sustituí por una nueva.

## 6. Recursos y costes: maqueta frente a producto
La maqueta no cuesta nada porque solo usa recursos gratuitos: Gemini en su plan gratuito, el generador de precios de
CYPE con un registro gratuito y una máquina virtual en VirtualBox en un ordenador propio.

El producto final sí tiene costes, aunque los técnicos son bajos. Según las estimaciones, la IA (Claude Sonnet) cuesta
unos 0,08 $ por presupuesto y el servidor en Hetzner unos 6 € al mes más IVA. El certificado HTTPS es gratuito con
Let's Encrypt. Stripe cobra un 1,5 % más 0,25 € por cada pago. La licencia de CYPE está aún por revisar, y no haría
falta si cada autónomo usa su propia tarifa de precios.

El mayor gasto es el mantenimiento, de unas 30 horas al mes. Cuando el proyecto crezca se podrá delegar a 12-15 €/hora,
lo que supone entre 360 y 450 € al mes.

Los ingresos vienen de una suscripción de 35 € al mes o de un pago de 5,99 € por presupuesto, los dos con IVA incluido.

Idea clave: con unos 18 suscriptores se cubren el mantenimiento más caro, el servidor, las comisiones de Stripe y la IA
(estimación: de cada suscripción quedan unos 28,93 € sin IVA; tras Stripe y unos 20 presupuestos al mes de IA, unos
26,7 €; 457 € de gastos fijos / 26,7 € ≈ 18). El servidor y la IA cuestan muy poco en comparación, así que el proyecto
se vuelve rentable con pocos clientes.

## 7. Siguientes pasos para convertirlo en producto
1. **Validar la herramienta con fontaneros reales:** en uno o dos días si los contactos tienen disponibilidad y ganas
   de responder (si no, puede llegar a una semana), hablar con entre 5 y 10 profesionales para
   reunir de 10 a 20 trabajos reales con su precio y preguntarles si pagarían por el servicio, con un coste que se
   limita a tiempo y contactos.
2. **Mejorar la precisión:** en una semana y media, corregir que la IA sume horas ya incluidas, ampliar el catálogo a
   entre 30 y 40 partidas y repetir la prueba hasta que la mayoría de casos queden dentro del ±10 %, con trabajo de
   desarrollo y los casos reales reunidos en el paso 1.

3. **Añadir cuentas de usuario:** en una semana y media, incorporar registro, inicio de sesión y contraseñas cifradas
   para que cada autónomo tenga su tarifa, los datos de su empresa y su historial. Se necesita una base de datos
   (PostgreSQL o SQLite).
4. **Integrar el cobro con Stripe:** en una semana y media, añadir la suscripción de 35 € al mes y el pago de 5,99 € por
   uso, con avisos de pago y facturas. Se necesita una cuenta de Stripe.
5. **Publicar la web en Internet:** en una semana, montarla en un servidor de Hetzner con su propio dominio, HTTPS
   gratuito con Let's Encrypt, copias de seguridad y vigilancia de caídas, con un coste de unos 6 € al mes por el
   servidor y de 10 a 15 € al año por el dominio.
6. **Cumplir con la normativa legal:** en una semana, preparar el contrato de encargo del tratamiento, el aviso legal,
   la política de privacidad, la de cookies y el aviso de uso de IA, partiendo de las plantillas de la AEPD y,
   preferiblemente, con la revisión de un asesor, cuyo coste habrá que consultar.
7. **Ampliar las funciones:** incorporar WhatsApp, abrir la herramienta a otros oficios y a particulares, admitir vídeos
   con audio e incluir las fotos en el PDF. Harán falta trabajo de desarrollo y la API de WhatsApp, que se paga por
   mensaje, y llevará varias semanas según cuántas ampliaciones se hagan.

Estas estimaciones suponen una sola persona a jornada completa que, como en la maqueta, se apoya en la IA para
desarrollar. Con los pasos 1 a 6 se tendría en unas 7 semanas (hasta 7 y media si el paso 1 se alarga) un producto
mínimo listo para vender, y las ampliaciones del paso 7 vendrían después. Lo más sensato es empezar por los pasos 1 y 2,
porque si los fontaneros no muestran interés o la precisión no mejora, no compensa construir el resto.
