"""Maqueta de presupuestos con IA para fontanería · fases 1-4: recorrido, propuesta de la IA, precio y PDF."""
import io
import json
import os
import time
import uuid
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, send_file, session, url_for

BASE = Path(__file__).resolve().parent
load_dotenv(BASE.parent / ".env")
import calculo  # noqa: E402
import ia  # noqa: E402  (después de cargar .env, que fija GEMINI_MODELOS)
import pdf  # noqa: E402

DATOS = Path(os.environ.get("CARPETA_DATOS", BASE.parent / "datos"))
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


def guardar_json(nombre, datos):
    (DATOS / nombre).write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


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


def leer_propuesta():
    """Propuesta guardada de la consulta en curso (la de la IA, con las correcciones del profesional), o None."""
    if "consulta" not in session or not (carpeta_consulta() / "propuesta.json").exists():
        return None
    return json.loads((carpeta_consulta() / "propuesta.json").read_text(encoding="utf-8"))


def presupuesto_actual():
    """Propuesta, precio calculado, tarifa y problemas que impiden emitir; None si aún no hay propuesta."""
    datos = leer_propuesta()
    if datos is None:
        return None
    t, catalogo = tarifa(), partidas()
    problemas = calculo.revisar(datos, catalogo)
    precio = calculo.calcular(datos, catalogo, t, session["franja"])
    motivos = {p["codigo"]: p.get("motivo", "") for p in datos["partidas"]}
    for linea in precio["lineas"]:
        linea["motivo"] = motivos.get(linea["codigo"], "")
    return datos, precio, t, problemas


def numero_presupuesto():
    return f"P-{time.strftime('%Y%m%d', time.localtime(session['inicio']))}-{session['consulta'][:6].upper()}"


def pagina_propuesta(error=None, estado=200, guardado=False):
    actual = presupuesto_actual()
    if not actual:
        return redirect(url_for("inicio"))
    datos, precio, t, problemas = actual
    minutos = (time.time() - session["inicio"]) / 60
    return render_template("propuesta.html", p=datos, c=precio, franja=t["franjas"][session["franja"]],
                           minutos=minutos, numero=numero_presupuesto(), validez=t["validez_dias"],
                           problemas=problemas, error=error, guardado=guardado), estado


@app.get("/propuesta")
def propuesta():
    return pagina_propuesta()


@app.post("/propuesta/horas")
def corregir_horas():
    """El profesional corrige las horas adicionales; el precio se vuelve a calcular en el servidor."""
    datos = leer_propuesta()
    if datos is None:
        return redirect(url_for("inicio"))
    try:
        minimo = float(request.form["horas_min"].replace(",", "."))
        maximo = float(request.form["horas_max"].replace(",", "."))
    except (KeyError, ValueError):
        return pagina_propuesta("Escribe las horas con números, por ejemplo 1 o 1,5.", 400)
    if minimo < 0 or maximo < 0:
        return pagina_propuesta("Las horas adicionales no pueden ser negativas.", 400)
    if minimo > maximo:
        return pagina_propuesta(f"Las horas mínimas ({minimo:g} h) no pueden ser más que las máximas ({maximo:g} h).", 400)
    datos.setdefault("horas_ia", [datos["horas_min"], datos["horas_max"]])  # lo que propuso la IA, para comparar
    datos["horas_min"], datos["horas_max"] = round(minimo, 2), round(maximo, 2)
    (carpeta_consulta() / "propuesta.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    return pagina_propuesta(guardado=True)


@app.get("/presupuesto.pdf")
def presupuesto_pdf():
    actual = presupuesto_actual()
    if not actual:
        return redirect(url_for("inicio"))
    datos, precio, t, problemas = actual
    if problemas:  # no se emite un PDF vacío, a cero o con el rango invertido
        return pagina_propuesta("No se puede descargar el PDF hasta corregir lo que se indica.", 409)
    numero = numero_presupuesto()
    contenido = pdf.generar(numero, t["empresa"], t["validez_dias"], datos, precio, t["franjas"][session["franja"]])
    return send_file(io.BytesIO(contenido), mimetype="application/pdf", as_attachment=True,
                     download_name=f"presupuesto-{numero}.pdf")


@app.route("/tarifa", methods=["GET", "POST"])
def mi_tarifa():
    t, catalogo = tarifa(), partidas()
    error = None
    if request.method == "POST":
        try:
            nueva_hora = numero(request.form["precio_hora"])
            nuevos_recargos = {f: numero(request.form[f"recargo_{f}"]) for f in t["recargos"]}
            nuevos = [(numero(request.form[f"precio_{p['codigo']}"]), numero(request.form[f"mo_{p['codigo']}"]))
                      for p in catalogo]
            validez = int(request.form["validez_dias"])
            empresa = {k: request.form[f"empresa_{k}"].strip()[:80] for k in t["empresa"]}
        except (KeyError, ValueError):
            error = "Revisa los números: deben ser 0 o más (la validez, en días enteros)."
        else:
            if any(mo > pr for pr, mo in nuevos):
                error = "La mano de obra de una partida no puede ser mayor que su precio."
            elif validez < 1 or not all(empresa.values()):
                error = "Rellena todos los datos de la empresa; la validez debe ser de 1 día o más."
        if not error:
            t["precio_hora"], t["recargos"] = nueva_hora, nuevos_recargos
            t["validez_dias"], t["empresa"] = validez, empresa
            for p, (pr, mo) in zip(catalogo, nuevos):
                if (p["precio"], p["mano_obra"]) != (pr, mo):
                    p["precio"], p["mano_obra"], p["origen"] = pr, mo, "Precio propio del autónomo"
            guardar_json("tarifa.json", t)
            guardar_json("partidas.json", catalogo)
            return render_template("tarifa.html", t=t, catalogo=catalogo, guardado=True)
    return render_template("tarifa.html", t=t, catalogo=catalogo, error=error), (400 if error else 200)


def numero(texto):
    valor = float(texto.replace(",", "."))
    if valor < 0:
        raise ValueError("negativo")
    return round(valor, 2)


@app.errorhandler(413)
def demasiado_grande(_):
    return render_template("inicio.html", franjas=tarifa()["franjas"],
                           error="Los archivos superan 60 MB. Reduce el tamaño e inténtalo de nuevo."), 413


if __name__ == "__main__":
    # Solo para probar en el PC; en la VM la arranca Gunicorn y PUERTO es el puerto publicado por Docker
    app.run(host="127.0.0.1", port=5000, debug=True)
