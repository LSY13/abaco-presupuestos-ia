# Borrador editable · desatasco C2 · 22/12/2026 10:53

**Entrada:** desatasco (EJ-DES, 80 €) y desplazamiento (EJ-DSP, 25 €), franja normal, IVA 21 %. Propuesta fija,
sin Gemini: la misma que dio la IA el 8 de diciembre, con 0,5-1,5 horas adicionales.

**Pasos:** abrir el borrador, poner 0 horas adicionales (el precio del desatasco ya incluye la mano de obra) y
pulsar «Recalcular». El servidor vuelve a calcular el precio.

**Resultado esperado:** base de 105,00 € y 127,05 € con IVA.

## Antes y después de corregir las horas

| | Antes (horas de la IA: 0,5-1,5 h) | Después (0 h, corregido) |
|---|---|---|
| Total de las partidas | 105,00 € | 105,00 € |
| Sin IVA (mínimo-máximo) | 117,76-143,28 € | 105,00-105,00 € |
| Con IVA (mínimo-máximo) | 142,49-173,37 € | 127,05-127,05 € |

**CORRECTO:**
después de la corrección, base de 105,00 € y 127,05 € con IVA.
PDF del presupuesto corregido: [desatasco-corregido.pdf](desatasco-corregido.pdf).

## Lo que no se puede emitir

| Caso | Qué indica la web | Descarga del PDF / guardado |
|---|---|---|
| Vacía (sin partidas) | La propuesta está vacía: no tiene ninguna partida del catálogo. | 409, sin PDF |
| Rango invertido (2 h mínimo, 1 h máximo) | El rango está invertido: las horas mínimas (2 h) son más que las máximas (1 h). | 409, sin PDF |
| Escribir -1 y 1 h en el formulario | Las horas adicionales no pueden ser negativas. | 400, no se guarda |
| Escribir 2 y 1 h en el formulario | Las horas mínimas (2 h) no pueden ser más que las máximas (1 h). | 400, no se guarda |
