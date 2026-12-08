"""Prueba de precisión con los casos de datos/casos.json: llama a la IA de verdad (gasta cuota del plan gratuito).

Criterio (opción a): el punto medio del rango, sin IVA, está a ±10 % del precio real.
Uso, desde maqueta/:  .\\.venv\\Scripts\\python.exe pruebas\\casos.py
"""
import json
import sys
import time
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "app"))
from dotenv import load_dotenv  # noqa: E402

load_dotenv(RAIZ / ".env")
import calculo  # noqa: E402
import ia  # noqa: E402

MARGEN = 10  # %
MAX_MINUTOS = 15


def leer(nombre):
    return json.loads((RAIZ / "datos" / nombre).read_text(encoding="utf-8"))


def main():
    catalogo, tarifa, casos = leer("partidas.json"), leer("tarifa.json"), leer("casos.json")
    filas = []
    for caso in casos:
        inicio = time.time()
        try:
            propuesta = ia.pedir_propuesta([], None, caso["descripcion"], catalogo)
        except Exception as e:  # el plan gratuito a veces está saturado
            filas.append({"id": caso["id"], "error": f"{type(e).__name__}: {str(e)[:120]}"})
            continue
        segundos = time.time() - inicio
        c = calculo.calcular(propuesta, catalogo, tarifa, caso["franja"])
        medio = (c["minimo"]["base"] + c["maximo"]["base"]) / 2
        desviacion = (medio - caso["precio_real"]) / caso["precio_real"] * 100
        filas.append({
            "id": caso["id"], "real": caso["precio_real"], "minimo": c["minimo"]["base"], "maximo": c["maximo"]["base"],
            "medio": round(medio, 2), "desviacion": round(desviacion, 1), "segundos": round(segundos, 1),
            "partidas": [f"{p['codigo']}×{p['cantidad']:g}" for p in propuesta["partidas"]],
            "horas": f"{propuesta['horas_min']:g}-{propuesta['horas_max']:g}", "modelo": propuesta["modelo"],
            "precision_ok": abs(desviacion) <= MARGEN, "tiempo_ok": segundos / 60 < MAX_MINUTOS,
        })

    lineas = [f"# Resultado de los casos · {datetime.now():%d/%m/%Y %H:%M}", "",
              f"Criterio: punto medio del rango sin IVA a ±{MARGEN} % del precio real; tiempo de la IA < {MAX_MINUTOS} min.", "",
              "| Caso | Real | Mín. | Máx. | Medio | Desviación | ±10 % | Tiempo IA | Partidas | Horas extra | Modelo |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for f in filas:
        if "error" in f:
            lineas.append(f"| {f['id']} | | | | | | ERROR | | {f['error']} | | |")
            continue
        lineas.append(f"| {f['id']} | {f['real']} € | {f['minimo']} € | {f['maximo']} € | {f['medio']} € | "
                      f"{f['desviacion']:+} % | {'OK' if f['precision_ok'] else 'FALLO'} | {f['segundos']} s | "
                      f"{', '.join(f['partidas'])} | {f['horas']} h | {f['modelo']} |")
    texto = "\n".join(lineas) + "\n"
    print(texto)
    salida = RAIZ / "pruebas" / "resultados" / f"casos-{datetime.now():%Y%m%d-%H%M}.md"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(texto, encoding="utf-8")
    print(f"Guardado en {salida}")


if __name__ == "__main__":
    main()
