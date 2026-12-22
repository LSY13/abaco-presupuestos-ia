# Diario del proyecto

Registro de lo que hago cada día: decisiones, fuentes consultadas, pruebas y bloqueos. Cada entrada con su fecha real.

| Fecha | Qué hice | Decisiones / resultado | Siguiente paso |
|---|---|---|---|
| 19 nov 2026 | Elección de la idea | Elegida C (presupuestos para oficios); descartadas A y B con su motivo | Paso 2: "qué mejora aportaría" en cada idea |
| 23 nov 2026 | Repaso y cierre de la investigación | Dossier completo salvo evidencia de un profesional (pendiente) y nota de autoría (al final) | Fase 2: desarrollo |
| 23 nov 2026 | Fase 1 · esqueleto de la web | Recorrido funcional: preguntar qué información hay, pedirla paso a paso, resumen; aviso de IA; datos de ejemplo | Fase 2: conexión con Gemini |
| 23 nov 2026 | Fase 2 · conexión con Gemini | Propuesta de la IA funcionando (plan gratuito, modelos de reserva por saturación); límite de vídeo de 5 s; mano de obra sin duplicar | Fase 3: cálculo del rango con la tarifa |
| 26 nov 2026 | Fase 3 · cálculo del precio y Mi tarifa | Rango mín./máx. con y sin IVA; recargo de franja sobre toda la mano de obra; tarifa editable; probado en el navegador (festivo y cambio de tarifa) | Fase 4: presupuesto en PDF |
| 26 nov 2026 | Fase 4 · presupuesto en PDF | PDF con empresa de ejemplo, número, fecha, validez de 14 días, partidas, rango con y sin IVA y aviso de IA; comprobado en el navegador | Fase 5: despliegue en la VM |
| 26 nov 2026 | Fase 5 · despliegue en la VM | Snapshot pre-presupuestos; código y .env por scp; compose -p presupuestos en 127.0.0.1:3021; copia de Nginx con huella; sitio presupuestos.abaco.test; DEV/PRUEBAS/ENSAYO intactos; presupuesto completo con foto desde la VM en 0,5 min. Error: comandos de la VM lanzados en PowerShell del PC (se borró el .env sobrante) | Snapshot presupuestos-ok; fase 6: pruebas |
| 8 dic 2026 | Fase 6 · pruebas | 3 casos provisionales (fuente pública): tiempo OK en los 3, ±10 % en 1 de 3; análisis de fallos; PRUEBAS.md | Casos reales del fontanero; documentación final |
| 8 dic 2026 | Cierre de lo obligatorio | Código de la VM = versión final; sin .env ni claves en Git; copia limpia instalada según el README: 13 pruebas OK y la app carga; añadido el paso del .env a las instrucciones locales | Ensayo; entrega el 9 dic |
| 18 dic 2026 | Segunda fase · fallo de la tarifa reproducido | Mismo presupuesto (número y fecha iguales): mínimo con IVA de 364,74 € a 391,02 € al pasar de 25,52 a 40 €/h; dos PDF guardados, sin corregir todavía | Borrador editable (22 dic) |
| 18 dic 2026 | Segunda fase · prueba a mano del fallo | Repetida en el navegador con la web de la VM: P-20261218-24473B pasa de 410,43 a 445,47 € con IVA al cambiar la tarifa | Borrador editable (22 dic) |
| 22 dic 2026 | Segunda fase · borrador editable | Importes separados (material y mano de obra por partida, total de partidas, horas aparte); el profesional corrige las horas y el servidor recalcula; propuesta vacía, invertida, con horas negativas o partida desconocida: aviso de qué corregir y sin PDF. Desatasco C2: de 117,76-143,28 € a 105,00 € (127,05 € con IVA). 25 pruebas OK | **Retomo el 11 ene:** añadir, cambiar y quitar partidas; confirmación antes de emitir y quitar «precio asegurado» y «revisado por el profesional»; guardar la versión emitida (fallo de la tarifa); modo manual sin Gemini; dos tarifas de ejemplo |
