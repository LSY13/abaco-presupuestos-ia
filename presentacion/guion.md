# Guion de la presentación (5-7 minutos + preguntas)

> Son **puntos de apoyo**, no un texto para leer: la guía pide explicar y defender con tus palabras.
> Ensáyalo en voz alta al menos dos veces, cronometrando.

## 1. El problema (≈ 1 min)
- Los fontaneros y autónomos de reformas tardan **24-48 horas** en dar un presupuesto (fuente: appfreeday.es).
- Quien contesta antes suele quedarse el trabajo; hacer presupuestos les quita horas fuera de su jornada.
- Cómo llegué a esta idea: comparé tres ideas (diagnóstico de averías de coches, informático de guardia para pymes,
  presupuestos para oficios) con los mismos criterios y elegí esta por viabilidad en tiempo y dinero.

## 2. La solución (≈ 1 min)
- Una web: el profesional sube **fotos, un vídeo corto y una descripción**, elige el horario, y en minutos tiene un
  presupuesto con **rango mínimo-máximo**, sin IVA y con IVA, en pantalla y en PDF.
- Idea clave: **la IA elige las partidas y las horas; el precio lo calcula el código con la tarifa del autónomo.**

## 3. Demo en directo (≈ 2-3 min)
Antes de empezar: VM encendida, navegador en http://presupuestos.abaco.test, una foto de prueba (no de un cliente) y
una descripción preparada (p. ej. "Termo eléctrico de 75 litros que gotea por abajo; cambiarlo por uno igual").
1. Inicio: señalar el **aviso de IA** (art. 50 del Reglamento de IA).
2. Marcar foto + descripción, franja **normal** → subir foto → descripción → **Analizar con IA**.
3. Enseñar el presupuesto: diagnóstico, partidas, mano de obra, **rango con y sin IVA**, dudas a comprobar, tiempo.
4. **Descargar PDF** y abrirlo.
5. (Si hay tiempo) repetir en **festivo**: solo sube la mano de obra, no el material.
6. (Si hay tiempo) **Mi tarifa**: cambiar el precio de la hora y ver que cambia el siguiente presupuesto.

**Plan B** si Gemini está saturado (error 503): explicar que es un límite del plan gratuito y que la web prueba un
modelo de reserva; enseñar la evidencia 08 y un PDF descargado antes.

## 4. Viabilidad comercial (≈ 1 min)
- Precio: **35 €/mes** o **5,99 € por presupuesto**, IVA incluido.
- Costes bajos: IA ~0,08 $ por presupuesto, servidor ~6 €/mes; el mayor gasto es el mantenimiento.
- Con **unos 18 suscriptores** se cubren todos los gastos, incluido el mantenimiento más caro.

## 5. Resultados y límites, con honestidad (≈ 1 min)
- Tiempo: objetivo < 15 min → **0,5 min** en la prueba completa.
- Precisión: **1 de 3** casos dentro del ±10 %; explicar por qué fallan los otros dos (IVA dudoso en el termo; la IA
  suma horas ya incluidas en el desatasco) y que los casos son de una fuente pública, no de un fontanero.
- Límites: HTTP sin cifrar, una sola tarifa (sin cuentas), plan gratuito a veces saturado.

## 6. Siguientes pasos y conclusión (≈ 30 s)
- Producto mínimo vendible en unas **7 semanas**: validar con fontaneros, mejorar la precisión, cuentas, Stripe,
  publicarla y cumplir la normativa.
- **Empezar por validar con fontaneros y mejorar la precisión**: si no funciona ahí, no compensa construir el resto.

## Preguntas que te pueden hacer (y la idea de la respuesta)
| Pregunta | Idea de la respuesta |
|---|---|
| ¿Por qué no deja que la IA calcule el precio? | Las IA se equivocan con las cuentas; así el importe es exacto y usa la tarifa del profesional |
| ¿Qué pasa si la IA se equivoca de partidas? | El profesional revisa antes de enviar; por eso salen "dudas a comprobar" y el aviso de IA |
| ¿Por qué Gemini en la maqueta y Claude en el producto? | Gemini gratis y acepta vídeo (la guía pide maqueta gratis); Claude no entrena con los datos de clientes |
| ¿Por qué falla la precisión? | Ver punto 5; y la solución está en el paso 2 de los siguientes pasos |
| ¿Por qué no cobra el recargo de festivo al termo? | Se separa material y mano de obra: el recargo solo sube el trabajo |
| ¿Cómo protege los datos de los clientes? | Solo datos de ejemplo en la maqueta; en el producto, contrato de encargo del tratamiento (RGPD) |
| ¿Por qué Docker y Nginx? | Como en el laboratorio: contenedor aislado solo en 127.0.0.1, Nginx como puerta, clave fuera del código |
| ¿Cuánto tardaría en venderse? | ~7 semanas para el producto mínimo; empezar por validar |
| ¿Has usado IA en el proyecto? | Responder con lo que se decida en la nota de autoría |
