# Pruebas de la maqueta

## 1. Pruebas automáticas (sin IA real)
`.\.venv\Scripts\python.exe -m pytest pruebas` → **25 pruebas, todas OK** (22 dic 2026; 13 el 8 dic).

| Prueba | Esperado | Obtenido |
|---|---|---|
| Inicio muestra el aviso de IA | Texto "inteligencia artificial" en la página | OK |
| Empezar sin marcar nada | Error 400 y aviso | OK |
| Recorrido completo (fotos, vídeo de 4 s, descripción) | Pide cada cosa en orden y guarda los archivos | OK |
| Formato no admitido (`.exe`) o más de 4 fotos | Aviso y no avanza | OK |
| Vídeo de 9 s o ilegible | Aviso con la duración / "no se ha podido leer" | OK |
| Propuesta de la IA (simulada) | Partidas, dudas, totales 364,74-395,62 € y PDF descargable | OK |
| Fallo de la IA (simulado) | Error 502 con aviso de reintentar | OK |
| Cálculo en franja normal y de tarde | Importes exactos; el recargo solo sube la mano de obra | OK |
| Mi tarifa: guardar, valores negativos o texto, mano de obra mayor que el precio, empresa vacía, validez 0 | Guarda lo correcto y rechaza lo incorrecto sin tocar los datos | OK |
| Servicio cerrado: desatasco 80 € + desplazamiento 25 €, sin horas (22 dic) | Base 105,00 €; 127,05 € con IVA | OK |
| Recargo de tarde: partida de 100 € con 40 € de mano de obra, +25 % | 60 € de material + 50 € de trabajo = 110 € (no 125 €) | OK |
| Propuesta inválida: horas negativas, mínimo mayor que el máximo, partida desconocida, vacía, cantidad 0 | La web indica qué corregir en cada caso | OK |
| Corregir horas del desatasco (0,5-1,5 h de la IA → 0 h) | Recalcula en el servidor: 105,00 € y 127,05 € con IVA; PDF descargable | OK |
| Horas mal escritas en el formulario (-1, 2 > 1, texto) | Aviso y no se guarda | OK |
| Descargar el PDF de una propuesta vacía o invertida | Bloqueado (409) con el aviso; no hay PDF | OK |

## 2. Pruebas manuales
| Prueba | Esperado | Obtenido | Evidencia |
|---|---|---|---|
| Recorrido en el navegador del PC | Recoge la información paso a paso | OK | — |
| Festivo frente a normal; cambio del precio de la hora | Sube solo la mano de obra; el siguiente presupuesto usa la tarifa nueva | OK | — |
| PDF | Empresa, número, fecha, validez, partidas, rango con y sin IVA, aviso de IA | OK | — |
| Despliegue en la VM | Contenedor en 127.0.0.1:3021, 200 a través de Nginx | OK | 03-06 |
| Desde el PC: sitio por nombre, puerto 3021, DEV/PRUEBAS/ENSAYO | OK; 3021 sin respuesta; los demás sin cambios | OK | 07a-07b |
| Presupuesto completo con foto desde la VM (franja de noche) | Cálculo correcto con +50 % en mano de obra, < 15 min | OK: 0,5 min | 08 |

## 3. Precisión con casos (IA real)
`.\.venv\Scripts\python.exe pruebas\casos.py` · criterio: el punto medio del rango sin IVA está a ±10 % del precio
real. Casos **provisionales con precios de una fuente pública** (appfreeday.es, medias orientativas), no de un
fontanero; se sustituirán por casos reales.

| Caso | Referencia | Rango sin IVA | Medio | Desviación | ±10 % | Tiempo IA |
|---|---|---|---|---|---|---|
| C1 · Cambiar termo de 75 l | 430 € | 313,68-339,20 € | 326,44 € | −24,1 % | FALLO | 5,5 s |
| C2 · Desatasco de inodoro | 100 € | 117,76-143,28 € | 130,52 € | +30,5 % | FALLO | 22,8 s |
| C3 · Fuga bajo el lavabo | 125 € | 110,52-136,04 € | 123,28 € | −1,4 % | OK | 4,9 s |

Resultado: **1 de 3 dentro del ±10 %; el tiempo se cumple en los 3** (`pruebas/resultados/casos-20261208-1323.md`).

Análisis de los fallos:
- **C1:** la fuente no dice si los 430 € llevan IVA. Si lo llevan, sin IVA serían 355 € y la desviación sería del
  −8 % (pasaría). Además, el precio de CYPE del termo (263,16 €) está por debajo del precio de mercado que da la fuente.
- **C2:** la IA añade 0,5-1,5 h extra a un desatasco cuyo precio ya incluye toda la mano de obra, y el precio del
  desatasco de la tarifa (80 €) es un dato de ejemplo sin confirmar.

## 4. Errores y límites conocidos
- La precisión depende de la tarifa: con precios de ejemplo o de CYPE no refleja el mercado real; cada autónomo debe
  poner los suyos en «Mi tarifa».
- La IA a veces suma horas extra a trabajos que ya incluyen la mano de obra (caso C2). **Sigue abierto en la IA**:
  la regla de las instrucciones no lo evita siempre. Desde el 22 dic el profesional ve esas horas aparte y las
  corrige en el borrador antes de descargarlo (ver la tabla de abajo).
- El plan gratuito de Gemini a veces responde 503 (mucha demanda) o 504; la web prueba otro modelo y, si fallan
  todos, pide reintentar.
- HTTP sin cifrar; las fotos no aparecen en el presupuesto; vídeo solo en MP4 o MOV.
- Las respuestas de la IA pueden variar entre ejecuciones con la misma entrada.
- Pendiente: repetir la prueba de precisión con 2-3 trabajos reales de un fontanero.
