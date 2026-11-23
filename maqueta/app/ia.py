"""Conexión con Gemini: le pasa fotos, vídeo, descripción y el catálogo de partidas, y recibe una propuesta ordenada.

La IA solo elige partidas, cantidades y horas; los precios los calcula después nuestro código (fase 3),
para que el importe no dependa de que la IA haga bien las cuentas.
"""
import mimetypes
import os
import struct
import time
from pathlib import Path

from pydantic import BaseModel, Field

# Modelos del plan gratuito, en orden de preferencia; si uno está saturado se prueba el siguiente
MODELOS = [m.strip() for m in os.environ.get("GEMINI_MODELOS", "gemini-3.5-flash-lite,gemini-3.5-flash").split(",")]


class PartidaPropuesta(BaseModel):
    codigo: str = Field(description="Código exacto de una partida del catálogo")
    cantidad: float = Field(description="Cantidad en la unidad de la partida (ud o m)")
    motivo: str = Field(description="Por qué hace falta, en una frase")


class Propuesta(BaseModel):
    diagnostico: str = Field(description="Qué le pasa a la instalación, en dos o tres frases")
    partidas: list[PartidaPropuesta]
    horas_min: float = Field(description="Horas de trabajo en el caso más favorable")
    horas_max: float = Field(description="Horas de trabajo en el caso más desfavorable")
    dudas: list[str] = Field(description="Lo que el fontanero debería comprobar en persona")
    confianza: str = Field(description="alta, media o baja, según lo claras que sean las pruebas")


def duracion_video(ruta):
    """Duración en segundos de un MP4/MOV, leída de la caja 'mvhd'; None si no se puede leer."""
    datos = Path(ruta).read_bytes()
    i = datos.find(b"mvhd")
    if i < 4:
        return None
    version = datos[i + 4]
    if version == 1:
        escala, duracion = struct.unpack(">IQ", datos[i + 24:i + 36])
    else:
        escala, duracion = struct.unpack(">II", datos[i + 16:i + 24])
    return duracion / escala if escala else None


def instrucciones(catalogo, descripcion):
    lineas = "\n".join(f"- {p['codigo']}: {p['descripcion']} ({p['unidad']})" for p in catalogo)
    return f"""Eres un fontanero con experiencia que prepara un borrador de presupuesto para otro profesional.
Analiza las fotos, el vídeo (sin audio) y la descripción, y propón el trabajo necesario.

Reglas:
- Usa solo códigos de este catálogo. Si falta algo, no lo inventes: añádelo a "dudas".
- El precio de cada partida YA incluye la mano de obra de instalarla. Las horas son solo para el trabajo que no
  cubre ninguna partida (localizar la avería, retirar lo viejo, trabajos auxiliares); si no hay, pon 0.
- El desplazamiento va como partida si procede.
- Si la información no basta para estar seguro, dilo en "dudas" y baja la confianza.

Catálogo de partidas:
{lineas}

Descripción del profesional:
{descripcion or "(sin descripción)"}"""


def pedir_propuesta(fotos, video, descripcion, catalogo, cliente=None):
    """Devuelve un dict con la Propuesta. 'cliente' permite inyectar uno falso en las pruebas."""
    from google import genai
    from google.genai import errors, types

    # Máximo 90 s por petición y 2 intentos por modelo: el plan gratuito a veces responde 503 (mucha demanda)
    cliente = cliente or genai.Client(
        api_key=os.environ["GEMINI_API_KEY"].strip(),
        http_options=types.HttpOptions(timeout=90_000, retry_options=types.HttpRetryOptions(attempts=2)),
    )
    partes = [instrucciones(catalogo, descripcion)]
    for ruta in fotos:
        tipo = mimetypes.guess_type(ruta)[0] or "image/jpeg"
        partes.append(types.Part.from_bytes(data=Path(ruta).read_bytes(), mime_type=tipo))
    if video:
        subido = cliente.files.upload(file=str(video))
        while subido.state and subido.state.name == "PROCESSING":  # Gemini procesa el vídeo antes de usarlo
            time.sleep(2)
            subido = cliente.files.get(name=subido.name)
        partes.append(subido)

    config = types.GenerateContentConfig(response_mime_type="application/json", response_schema=Propuesta)
    ultimo_error = None
    for modelo in MODELOS:
        try:
            respuesta = cliente.models.generate_content(model=modelo, contents=partes, config=config)
            break
        except errors.APIError as e:
            # 429 cuota, 503 mucha demanda, 504 tiempo agotado: probar el siguiente modelo gratuito
            if e.code not in (429, 503, 504):
                raise
            ultimo_error = e
    else:
        raise ultimo_error

    propuesta = Propuesta.model_validate_json(respuesta.text)
    validos = {p["codigo"] for p in catalogo}
    propuesta.partidas = [p for p in propuesta.partidas if p.codigo in validos and p.cantidad > 0]
    return dict(propuesta.model_dump(), modelo=modelo)
