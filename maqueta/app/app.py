"""Maqueta de presupuestos con IA para fontanería · fase 1: recorrido de la web, sin IA todavía."""
import json
import os
import uuid
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, session, url_for

BASE = Path(__file__).resolve().parent
DATOS = BASE.parent / "datos"
SUBIDAS = Path(os.environ.get("CARPETA_SUBIDAS", BASE.parent / "subidas"))

MAX_FOTOS = 4
EXT_FOTO = {".jpg", ".jpeg", ".png", ".webp"}
EXT_VIDEO = {".mp4", ".mov", ".webm"}

# Orden en el que la web pide cada tipo de información
PASOS = ["fotos", "video", "descripcion"]

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)
app.config["MAX_CONTENT_LENGTH"] = 60 * 1024 * 1024  # 60 MB por envío


def tarifa():
    return json.loads((DATOS / "tarifa.json").read_text(encoding="utf-8"))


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
    session.update(consulta=uuid.uuid4().hex, pasos=elegidos, franja=franja, fotos=[], video=None, descripcion="")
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
    # La duración del vídeo (5 s como máximo) se comprobará en la fase 2, al leerlo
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


@app.errorhandler(413)
def demasiado_grande(_):
    return render_template("inicio.html", franjas=tarifa()["franjas"],
                           error="Los archivos superan 60 MB. Reduce el tamaño e inténtalo de nuevo."), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PUERTO", 5000)), debug=True)
