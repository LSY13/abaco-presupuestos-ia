# Borrador editable, prueba a mano · 22/12/2026

Hecha por Samy en el navegador del PC (`http://127.0.0.1:5000`), con Gemini y la tarifa de ejemplo. Aviso: «El inodoro
del baño está atascado: al tirar de la cadena el agua sube y tarda en bajar. Ya he probado con un desatascador sin
resultado.» Franja normal. Presupuesto P-20261222-132ECB.

| Paso | Resultado | Captura |
|---|---|---|
| 1. Propuesta de la IA | Desatasco (80 €) y desplazamiento (25 €), total de partidas 105,00 €; **la IA añade 1-2 h** (25,52-51,04 €). Total con IVA 157,93-188,81 € | [1](1-borrador-ia-1-2h.png) |
| 2. Corregir las horas a 0 y 0 | «Horas corregidas», «La IA propuso 1.0–2.0 h»; **105,00 € sin IVA y 127,05 € con IVA** | [2](2-corregido-0h-105.png) |
| 3. Escribir 2 y 1 h | Aviso: «Las horas mínimas (2 h) no pueden ser más que las máximas (1 h).» No se guarda | [3](3-aviso-rango-invertido.png) |
| 4. Escribir -1 y 1 h | Aviso: «Las horas adicionales no pueden ser negativas.» No se guarda (siguen 0,0–0,0 h) | [4](4-aviso-horas-negativas.png) |

**Correcto:** el mismo resultado que la [prueba con datos fijos](../20261222-1053/resultado.md). La IA sigue
añadiendo horas a un servicio que ya incluye la mano de obra; ahora el profesional lo ve y lo corrige antes de emitir.
