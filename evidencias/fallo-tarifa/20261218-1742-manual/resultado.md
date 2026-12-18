# Fallo de la tarifa, prueba a mano · 18/12/2026

Hecha por Samy en el navegador, con la web desplegada en la máquina virtual (`presupuestos.abaco.test`) y Gemini.

**Pasos:** pedir un presupuesto para cambiar un termo de 75 l, descargar el PDF con 25,52 €/h (17:42), cambiar la tarifa a 40 €/h en «Mi tarifa» y descargar otra vez el mismo presupuesto (17:43).

**Resultado esperado:** la segunda descarga conserva el número, la fecha y los importes de la primera.

**Resultado obtenido** (leído de los dos PDF):

| | [Antes](1-antes-25.52.pdf) | [Después](2-despues-40.pdf) |
|---|---|---|
| Número | P-20261218-24473B | P-20261218-24473B |
| Fecha | 18/12/2026 | 18/12/2026 |
| Precio por hora | 25,52 € | 40,00 € |
| Mano de obra adicional (2 h) | 51,04 € | 80,00 € |
| Total sin IVA | 339,20 € | 368,16 € |
| Total con IVA | 410,43 € | 445,47 € |

**FALLO REPRODUCIDO: el mismo presupuesto cambia al modificar la tarifa.**

Los importes no coinciden con los de la [prueba con datos fijos](../20261218-1734/resultado.md) (364,74 y 391,02 €) porque aquí las partidas y las horas las propuso Gemini: añadió el desplazamiento y 2 horas adicionales.
