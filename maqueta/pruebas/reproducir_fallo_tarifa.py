"""Reproduce el fallo de la tarifa: emitir un presupuesto, cambiar el precio por hora y descargar el mismo otra vez.

No llama a Gemini (propuesta fija) y trabaja con una copia temporal de los datos.
Ejecutar desde maqueta/: python pruebas/reproducir_fallo_tarifa.py
Guarda los dos PDF y el resultado en evidencias/fallo-tarifa/<fecha-hora>/.
"""
import os
import re
import shutil
import sys
import tempfile
import zlib
from datetime import datetime
from pathlib import Path

MAQUETA = Path(__file__).resolve().parent.parent
TEMPORAL = Path(tempfile.mkdtemp(prefix="fallo-tarifa-"))
shutil.copytree(MAQUETA / "datos", TEMPORAL / "datos")
os.environ["CARPETA_DATOS"] = str(TEMPORAL / "datos")
os.environ["CARPETA_SUBIDAS"] = str(TEMPORAL / "subidas")
sys.path.insert(0, str(MAQUETA / "app"))
import app as web  # noqa: E402

# Datos fijos: termo de 263,16 € y entre 1,5 y 2,5 horas adicionales
PROPUESTA = {"diagnostico": "Caso fijo de prueba: sustitución de un termo de 75 l.", "confianza": "alta",
             "horas_min": 1.5, "horas_max": 2.5, "dudas": [], "modelo": "ninguno (propuesta fija)",
             "partidas": [{"codigo": "ICA010", "cantidad": 1, "motivo": "Caso fijo"}]}


def descargar(cliente, destino):
    """Descarga el PDF y lee de él el número, la fecha y los totales con IVA."""
    r = cliente.get("/presupuesto.pdf")
    assert r.status_code == 200 and r.mimetype == "application/pdf"
    destino.write_bytes(r.data)
    texto = ""
    for bloque in re.findall(rb"stream\r?\n(.*?)\r?\nendstream", r.data, re.S):
        try:
            texto += zlib.decompress(bloque).decode("cp1252", "replace")
        except zlib.error:
            pass
    totales = re.findall(r"\(([\d.]+,\d\d) €\)", texto[texto.index("TOTAL CON IVA"):])
    return {"numero": re.search(r"P-\d{8}-[0-9A-F]{6}", texto).group(), "fecha": re.search(r"\d\d/\d\d/\d{4}", texto).group(),
            "minimo": totales[0], "maximo": totales[1]}


def cambiar_tarifa(cliente, precio_hora):
    """Cambia el precio por hora con el mismo formulario que usa el profesional; lo demás queda igual."""
    t = web.tarifa()
    datos = {"precio_hora": precio_hora, "validez_dias": t["validez_dias"]}
    datos |= {f"recargo_{k}": v for k, v in t["recargos"].items()}
    datos |= {f"empresa_{k}": v for k, v in t["empresa"].items()}
    for p in web.partidas():
        datos |= {f"precio_{p['codigo']}": p["precio"], f"mo_{p['codigo']}": p["mano_obra"]}
    assert cliente.post("/tarifa", data=datos).status_code == 200
    assert web.tarifa()["precio_hora"] == precio_hora


def main():
    ahora = datetime.now()
    salida = MAQUETA.parent / "evidencias" / "fallo-tarifa" / f"{ahora:%Y%m%d-%H%M}"
    salida.mkdir(parents=True, exist_ok=True)
    web.ia.pedir_propuesta = lambda *a, **k: PROPUESTA
    cliente = web.app.test_client()
    cambiar_tarifa(cliente, 25.52)
    cliente.post("/empezar", data={"descripcion": "1", "franja": "normal"})
    cliente.post("/paso/0", data={"descripcion": "Cambiar un termo de 75 litros"})
    cliente.post("/analizar")
    antes = descargar(cliente, salida / "1-antes-25.52.pdf")
    cambiar_tarifa(cliente, 40.0)
    despues = descargar(cliente, salida / "2-despues-40.pdf")

    cambia = antes != despues
    conclusion = ("FALLO REPRODUCIDO: el mismo presupuesto cambia al modificar la tarifa." if cambia
                  else "SIN FALLO: el presupuesto original se conserva.")
    filas = "\n".join(f"| {n} | {antes[k]} | {despues[k]} |" for n, k in
                      (("Número", "numero"), ("Fecha", "fecha"), ("Mínimo con IVA (€)", "minimo"), ("Máximo con IVA (€)", "maximo")))
    informe = f"""# Fallo de la tarifa · {ahora:%d/%m/%Y %H:%M}

**Entrada:** termo de 263,16 € (ICA010), entre 1,5 y 2,5 horas adicionales, franja normal, IVA 21 %. Propuesta fija, sin Gemini.

**Pasos:** descargar el PDF con 25,52 €/h, cambiar la tarifa a 40 €/h en «Mi tarifa» y descargar otra vez el mismo presupuesto.

**Resultado esperado:** la segunda descarga conserva el número, la fecha y los importes de la primera.

**Resultado obtenido** (leído de los dos PDF):

| | Antes (25,52 €/h) | Después (40 €/h) |
|---|---|---|
{filas}

**{conclusion}**
"""
    (salida / "resultado.md").write_text(informe, encoding="utf-8")
    print(informe, "Guardado en", salida)


if __name__ == "__main__":
    try:
        main()
    finally:
        shutil.rmtree(TEMPORAL, ignore_errors=True)
