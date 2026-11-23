"""Maqueta de presupuestos con IA para fontanería · fases 1-2: recorrido de la web y propuesta de la IA."""
import json
import os
import time
import uuid
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session, url_for

BASE = Path(__file__).resolve().parent
load_dotenv(BASE.parent / ".env")
import ia  # noqa: E402  (después de cargar .env, que fija GEMINI_MODELOS)

DATOS = BASE.parent / "datos"
SUBIDAS = Path(os.environ.get("CARPETA_SUBIDAS", BASE.parent / "subidas"))

MAX_FOTOS = 4
MAX_SEGUNDOS_VIDEO = 5
EXT_FOTO = {".jpg", ".jpeg", ".png", ".webp"}
EXT_VIDEO = {".mp4", ".mov"}

# Orden en el que la web pide cada tipo de información
PASOS = ["fotos", "video", "descripcion"]

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)
app.config["MAX_CONTENT_LENGTH"] = 60 * 1024 * 1024  # 60 MB por envío


def tarifa():
    return json.loads((DATOS / "tarifa.json").read_text(encoding="utf-8"))


def partidas():
    return json.loads((DATOS / "partidas.json").read_text(encoding="utf-8"))


def carpeta_consulta():
    return SUBIDAS / session["consulta"]


@app.get("/")
def inicio():
    return render_template("inicio.html", franjas=tarifa()["franjas"])


@app.post("/empezar")
def empezar():
    elegidos = [p for p in PASOS if request.form.get(p)]
    franja = request.form.get("franja")
    if not elegidos or franja not in tarifa()["franjas"]:
        return render_template("inicio.html", franjas=tarifa()["franjas"],
                               error="Marca al menos un tipo de información y la franja horaria."), 400
    session.clear()
    session.update(consulta=uuid.uuid4().hex, pasos=elegidos, franja=franja, fotos=[], video=None, descripcion="",
                   inicio=time.time())
    carpeta_consulta().mkdir(parents=True, exist_ok=True)
    return redirect(url_for("paso", n=0))


@app.route("/paso/<int:n>", methods=["GET", "POST"])
def paso(n):
    pasos = session.get("pasos")
    if not pasos or n >= len(pasos):
        return redirect(url_for("inicio"))
    tipo = pasos[n]
    error = None
    if request.method == "POST":
        error = guardar(tipo)
        if not error:
            siguiente = n + 1
            return redirect(url_for("paso", n=siguiente) if siguiente < len(pasos) else url_for("resumen"))
    return render_template("paso.html", tipo=tipo, n=n, total=len(pasos), max_fotos=MAX_FOTOS, error=error)


def guardar(tipo):
    """Guarda lo enviado en el paso; devuelve un mensaje de error o None."""
    if tipo == "descripcion":
        texto = request.form.get("descripcion", "").strip()
        if len(texto) < 10:
            return "Describe el trabajo con al menos 10 caracteres."
        session["descripcion"] = texto
        return None

    archivos = [f for f in request.files.getlist(tipo) if f.filename]
    permitidas = EXT_FOTO if tipo == "fotos" else EXT_VIDEO
    maximo = MAX_FOTOS if tipo == "fotos" else 1
    if not archivos:
        return "No has seleccionado ningún archivo."
    if len(archivos) > maximo:
        return f"Como máximo {maximo} archivo(s)."
    nombres = []
    for f in archivos:
        ext = Path(f.filename).suffix.lower()
        if ext not in permitidas:
            return f"Formato no admitido: {ext or 'sin extensión'}."
        nombre = f"{tipo}-{len(nombres) + 1}{ext}"
        f.save(carpeta_consulta() / nombre)
        nombres.append(nombre)
    if tipo == "video":
        segundos = ia.duracion_video(carpeta_consulta() / nombres[0])
        if segundos is None:
            return "No se ha podido leer la duración del vídeo. Prueba con otro archivo MP4 o MOV."
        if segundos > MAX_SEGUNDOS_VIDEO + 0.5:  # medio segundo de margen por el redondeo de los móviles
            return f"El vídeo dura {segundos:.1f} s; el máximo son {MAX_SEGUNDOS_VIDEO} s."
    if tipo == "fotos":
        session["fotos"] = nombres
    else:
        session["video"] = nombres[0]
    return None


@app.get("/resumen")
def resumen():
    if "consulta" not in session:
        return redirect(url_for("inicio"))
    t = tarifa()
    return render_template("resumen.html", s=session, franja=t["franjas"][session["franja"]],
                           recargo=t["recargos"][session["franja"]])


@app.post("/analizar")
def analizar():
    if "consulta" not in session:
        return redirect(url_for("inicio"))
    carpeta = carpeta_consulta()
    fotos = [carpeta / f for f in session["fotos"]]
    video = carpeta / session["video"] if session["video"] else None
    try:
        propuesta = ia.pedir_propuesta(fotos, video, session["descripcion"], partidas())
    except Exception as e:  # sin conexión, cuota del plan gratuito agotada, respuesta inválida…
        app.logger.warning("Fallo de la IA: %s", e)
        return render_template("resumen.html", s=session, franja=tarifa()["franjas"][session["franja"]],
                               recargo=tarifa()["recargos"][session["franja"]],
                               error="La IA no ha podido responder. Espera un minuto y vuelve a intentarlo."), 502
    (carpeta / "propuesta.json").write_text(json.dumps(propuesta, ensure_ascii=False, indent=2), encoding="utf-8")
    return redirect(url_for("propuesta"))


@app.get("/propuesta")
def propuesta():
    if "consulta" not in session or not (carpeta_consulta() / "propuesta.json").exists():
        return redirect(url_for("inicio"))
    datos = json.loads((carpeta_consulta() / "propuesta.json").read_text(encoding="utf-8"))
    catalogo = {p["codigo"]: p for p in partidas()}
    lineas = [dict(p, **catalogo[p["codigo"]]) for p in datos["partidas"]]
    minutos = (time.time() - session["inicio"]) / 60
    return render_template("propuesta.html", p=datos, lineas=lineas, minutos=minutos)


@app.errorhandler(413)
def demasiado_grande(_):
    return render_template("inicio.html", franjas=tarifa()["franjas"],
                           error="Los archivos superan 60 MB. Reduce el tamaño e inténtalo de nuevo."), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PUERTO", 5000)), debug=True)
