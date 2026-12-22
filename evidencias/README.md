# Evidencias

Capturas del desarrollo. Ninguna muestra claves ni datos reales de clientes.

| Captura | Qué demuestra |
|---|---|
| [fase1-servidor-de-desarrollo-flask](fase1-servidor-de-desarrollo-flask.png) | La web arranca en el PC con el servidor de desarrollo de Flask (aviso: no apto para producción; en la VM se usa Gunicorn) |
| 01 · snapshot `pre-presupuestos` | Punto de vuelta de la VM antes del despliegue *(captura pendiente)* |
| [02](02-env-en-la-vm-solo-nombres.png) | `.env` en la VM con `GEMINI_API_KEY`, `PUERTO`, `TAG` y `SECRET_KEY`: se muestran solo los nombres |
| [03](03-compose-up-recursos-creados.png) | `docker compose -p presupuestos up -d --build`: imagen, red, dos volúmenes y contenedor creados |
| [04](04-ps-curl-200-volumenes.png) | Contenedor `Up` solo en `127.0.0.1:3021`, responde 200 y existen los volúmenes de datos y subidas |
| [05](05-copia-nginx-huellas-vm-y-pc.png) | Copia de `/etc/nginx` antes del cambio, con la misma huella SHA-256 en la VM y en el PC |
| [06](06-nginx-t-reload-200.png) | `nginx -t` correcto, `reload` y 200 por nombre a través de Nginx |
| [07a](07a-comprobar-sitio-presupuestos-3021-dev.png) · [07b](07b-comprobar-sitio-pruebas-ensayo.png) | Desde el PC: presupuestos OK, el 3021 sin respuesta desde fuera, y DEV, PRUEBAS y ENSAYO sin cambios |
| [08](08-presupuesto-desde-la-vm.png) | Presupuesto completo desde la VM (franja de noche, +50 % sobre la mano de obra) en 0,5 minutos |
| [Fallo de la tarifa](fallo-tarifa/20261218-1734/resultado.md) ([antes](fallo-tarifa/20261218-1734/1-antes-25.52.pdf) · [después](fallo-tarifa/20261218-1734/2-despues-40.pdf)) | Antes de corregirlo: el mismo presupuesto pasa de 364,74 a 391,02 € al cambiar la tarifa. Se repite con `maqueta/pruebas/reproducir_fallo_tarifa.py` |
| [Fallo de la tarifa, a mano](fallo-tarifa/20261218-1742-manual/resultado.md) | La misma comprobación hecha en el navegador contra la VM, con Gemini: de 410,43 a 445,47 € con el mismo número |
| [Borrador editable](borrador-editable/20261222-1053/resultado.md) ([PDF](borrador-editable/20261222-1053/desatasco-corregido.pdf)) | El desatasco pasa de 117,76-143,28 € a 105,00 € (127,05 € con IVA) al quitar las horas que añadió la IA; la propuesta vacía o invertida no se puede descargar. Se repite con `maqueta/pruebas/borrador_desatasco.py` |
| [Borrador editable, a mano](borrador-editable/20261222-1128-manual/resultado.md) | En el navegador con Gemini: la IA añade 1-2 h al desatasco; corregido a 0 h da 105,00 € (127,05 € con IVA); avisos de rango invertido y horas negativas (4 capturas) |
