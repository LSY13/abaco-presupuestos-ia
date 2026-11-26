FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY datos/ datos/
# Usuario sin privilegios; datos y subidas son volúmenes (la primera vez Docker copia aquí el contenido de la imagen)
RUN useradd --system --uid 10001 web && mkdir subidas && chown -R web datos subidas
USER web

ENV CARPETA_DATOS=/app/datos CARPETA_SUBIDAS=/app/subidas
EXPOSE 8080
# 2 procesos; 300 s de margen porque la IA puede tardar (reintentos y modelo de reserva)
CMD ["gunicorn", "--chdir", "app", "--bind", "0.0.0.0:8080", "--workers", "2", "--timeout", "300", "app:app"]
