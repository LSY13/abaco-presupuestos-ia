# Maqueta · Presupuestos con IA para fontanería

Página web en la que un fontanero describe un trabajo con fotos, un vídeo corto y texto, y recibe un presupuesto
con un rango de precio mínimo-máximo, en pantalla y en PDF, calculado con su propia tarifa.

## Requisitos (qué tiene que hacer)
1. Preguntar qué información hay (fotos, vídeo o solo descripción) y pedirla una cosa cada vez.
2. Aceptar fotos, un vídeo de 5 segundos como máximo (sin analizar el audio) y texto.
3. Calcular el presupuesto con las partidas de CYPE y la tarifa de cada autónomo, que puede editar sus precios y
   el precio de su hora según el horario.
4. Dar un rango de precio mínimo-máximo.
5. Mostrar el presupuesto en pantalla y en PDF.
6. Avisar de que se usa IA al entrar en la web y en el presupuesto (art. 50 del Reglamento de IA).

## Criterios de aceptación (cuándo está bien)
- El presupuesto se obtiene en **menos de 15 minutos**.
- Con los casos de ejemplo, el precio real queda dentro de un **±10 %** (si el real son 1.000 €, entre 900 € y 1.100 €).
- Solo datos de ejemplo; la clave de Gemini nunca en el código ni en Git.

## Estado
| Parte | Estado |
|---|---|
| Estructura del proyecto | Funciona |
| Recorrido de la web (preguntar qué hay, pedirlo paso a paso, resumen) y aviso de IA | Funciona (4 pruebas) |
| Datos: 13 partidas de CYPE + 5 de ejemplo; tarifa de ejemplo | Funciona · el ejemplo está pendiente de confirmar con un fontanero |
| Duración máxima del vídeo (5 s), leída del archivo MP4/MOV | Funciona |
| Propuesta de la IA (Gemini, plan gratuito): diagnóstico, partidas del catálogo, horas extra, dudas y confianza | Funciona (prueba real: 3-17 s) |
| Cálculo del rango (mín./máx.) con la tarifa: recargo por franja sobre toda la mano de obra, sin IVA y con IVA (21 %) | Funciona (12 pruebas) |
| Página «Mi tarifa»: datos de la empresa, validez, precio de la hora, recargos y precio / mano de obra de cada partida | Funciona |
| Presupuesto en PDF: datos de la empresa (ejemplo, editables), número, fecha, validez (14 días), partidas, rango con y sin IVA, aviso de IA | Funciona (13 pruebas) |
| Despliegue en la VM: Docker + Gunicorn en 127.0.0.1:3021, Nginx con `presupuestos.abaco.test`, volúmenes de datos y subidas | Funciona (26 nov; evidencias 02-08) |
| Pruebas: 13 automáticas, manuales y 3 casos provisionales (tiempo OK; ±10 %: 1 de 3) | Hecho · ver [PRUEBAS.md](PRUEBAS.md) |

## Cómo se calcula el precio
- La IA elige las partidas del catálogo, sus cantidades y las horas extra (mínimo y máximo); **no calcula precios**.
- Cada partida tiene su precio y la parte que es mano de obra. El recargo de la franja horaria se aplica a toda la
  mano de obra: la de las partidas y la de las horas extra.
- Mínimo = partidas + horas mínimas; máximo = partidas + horas máximas. Se muestran sin IVA, el IVA y el total.

## Límites conocidos
- El plan gratuito de Gemini a veces responde 503 (mucha demanda) o 504 (tiempo agotado). La web prueba otro modelo
  gratuito (`GEMINI_MODELOS` en `.env`) y, si todos fallan, pide reintentar en un minuto.
- En el plan gratuito Google puede usar lo enviado para mejorar sus productos: solo datos de ejemplo.
- La web va por HTTP sin cifrar ("No es seguro" en el navegador); la versión comercial necesitaría HTTPS.
- Las fotos y el vídeo solo sirven de entrada para la IA: no aparecen en el presupuesto ni en el PDF.
- El vídeo solo se admite en MP4 o MOV (formatos de los móviles), porque su duración se lee del propio archivo.

## Estructura
| Ruta | Qué es |
|---|---|
| `app/` | Código de la web (Flask) |
| `app/templates/` · `app/static/` | Páginas HTML y estilos |
| `datos/partidas.json` | Partidas de fontanería (de CYPE), con precios editables |
| `datos/tarifa.json` | Tarifa del autónomo: datos de la empresa (ficticios), validez, precio de la hora, recargos e IVA |
| `datos/casos.json` | Casos de ejemplo con su precio real, para la prueba del ±10 % |
| `pruebas/` | Pruebas automáticas (`python -m pytest pruebas`) |
| `requirements.txt` | Librerías de Python |
| `.env.example` | Plantilla de configuración (la real, `.env`, no se sube) |
| `Dockerfile` · `compose.yaml` · `.dockerignore` | Contenedor para la VM |
| `requirements-dev.txt` | Librerías extra para las pruebas |
| `../nginx/presupuestos.abaco.test` | Bloque de Nginx del sitio |

## Desplegar en la VM (Docker + Gunicorn + Nginx)
Proyecto `presupuestos`, contenedor en `127.0.0.1:3021` de la VM, Nginx delante con el nombre
`presupuestos.abaco.test` (bloque en `nginx/presupuestos.abaco.test`). Datos y archivos subidos en volúmenes
(`presupuestos_datos`, `presupuestos_subidas`).
1. En la carpeta `maqueta/` de la VM, crear `.env` a partir de `.env.example` con la clave de Gemini, `TAG`,
   `PUERTO` y `SECRET_KEY` (`openssl rand -hex 32`); `chmod 600 .env`.
2. `sudo docker compose -p presupuestos config --quiet` y `sudo docker compose -p presupuestos up -d --build`.
3. Copiar el bloque de Nginx a `sites-available`, enlazarlo en `sites-enabled`, `sudo nginx -t` y `reload`.
4. En el PC, añadir `192.168.56.102  presupuestos.abaco.test` al archivo `hosts` y abrir http://presupuestos.abaco.test.

## Pruebas automáticas
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest pruebas
```

## Probarla en el PC (sin la VM)
1. Crear el entorno e instalar: `py -m venv .venv` y `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.
2. Copiar `.env.example` a `.env` y poner la clave de Gemini en `GEMINI_API_KEY` (sin ella todo funciona salvo
   «Analizar con IA»).
3. Arrancar:
```powershell
cd C:\Users\ghall\abaco-proyecto\maqueta
.\.venv\Scripts\python.exe app\app.py
```
Abrir http://127.0.0.1:5000 en el navegador. Ctrl+C para pararla.
