"""Evidencia del borrador editable: el desatasco C2 antes y después de corregir las horas, y qué pasa con una
propuesta vacía o con el rango invertido.

No llama a Gemini (propuestas fijas, como la que dio en la prueba del 8 de diciembre) y trabaja con una copia
temporal de los datos. Ejecutar desde maqueta/: python pruebas/borrador_desatasco.py
Guarda el resultado y el PDF corregido en evidencias/borrador-editable/<fecha-hora>/.
"""
import os
import re
import shutil
import sys
import tempfile
from datetime import datetime
from pathlib import Path

MAQUETA = Path(__file__).resolve().parent.parent
TEMPORAL = Path(tempfile.mkdtemp(prefix="borrador-"))
shutil.copytree(MAQUETA / "datos", TEMPORAL / "datos")
os.environ["CARPETA_DATOS"] = str(TEMPORAL / "datos")
os.environ["CARPETA_SUBIDAS"] = str(TEMPORAL / "subidas")
sys.path.insert(0, str(MAQUETA / "app"))
import app as web  # noqa: E402

DESATASCO = [{"codigo": "EJ-DES", "cantidad": 1, "motivo": "Desatascar el inodoro"},
             {"codigo": "EJ-DSP", "cantidad": 1, "motivo": "Desplazamiento al domicilio"}]
BASE = {"diagnostico": "Inodoro atascado; el desatascador de ventosa no ha funcionado.", "confianza": "media",
        "dudas": [], "modelo": "ninguno (propuesta fija)"}


def consulta(cliente, propuesta):
    web.ia.pedir_propuesta = lambda *a, **k: {**BASE, **propuesta}
    cliente.post("/empezar", data={"descripcion": "1", "franja": "normal"})
    cliente.post("/paso/0", data={"descripcion": "El inodoro del baño está atascado"})
    cliente.post("/analizar")


def importes(html):
    """Total de las partidas y totales sin IVA y con IVA (mínimo y máximo) tal como se ven en la página."""
    euros = lambda patron: re.findall(r"([\d.]+) €", re.search(patron, html, re.S).group(0))
    return {"partidas": euros(r"Total de las partidas.*?</tr>")[0], "sin_iva": euros(r"<td>Sin IVA</td>.*?</tr>"),
            "con_iva": euros(r"<th>Total con IVA</th>.*?</tr>")}


def coma(x):
    return x.replace(".", ",")


def main():
    ahora = datetime.now()
    salida = MAQUETA.parent / "evidencias" / "borrador-editable" / f"{ahora:%Y%m%d-%H%M}"
    salida.mkdir(parents=True, exist_ok=True)
    cliente = web.app.test_client()

    # 1. El desatasco con las horas que propuso la IA y después de que el profesional las quite
    consulta(cliente, {"partidas": DESATASCO, "horas_min": 0.5, "horas_max": 1.5})
    antes = importes(cliente.get("/propuesta").get_data(as_text=True))
    r = cliente.post("/propuesta/horas", data={"horas_min": "0", "horas_max": "0"})
    despues = importes(r.get_data(as_text=True))
    pdf = cliente.get("/presupuesto.pdf")
    (salida / "desatasco-corregido.pdf").write_bytes(pdf.data)

    # 2. Propuestas que no se pueden emitir
    bloqueos = []
    for nombre, propuesta in (("Vacía (sin partidas)", {"partidas": [], "horas_min": 0, "horas_max": 0}),
                              ("Rango invertido (2 h mínimo, 1 h máximo)", {"partidas": DESATASCO, "horas_min": 2, "horas_max": 1})):
        consulta(cliente, propuesta)
        html = cliente.get("/propuesta").get_data(as_text=True)
        avisos = re.findall(r"<li>(.*?)</li>", re.search(r"Antes de emitir, corrige.*?</ul>", html, re.S).group(0))
        descarga = cliente.get("/presupuesto.pdf")
        bloqueos.append(f"| {nombre} | {'; '.join(avisos)} | {descarga.status_code}, "
                        f"{'sin PDF' if descarga.mimetype != 'application/pdf' else 'PDF'} |")
    # 3. Horas mal escritas en el formulario
    consulta(cliente, {"partidas": DESATASCO, "horas_min": 0, "horas_max": 1})
    for valores in ({"horas_min": "-1", "horas_max": "1"}, {"horas_min": "2", "horas_max": "1"}):
        r = cliente.post("/propuesta/horas", data=valores)
        aviso = re.search(r'<p class="error">(.*?)</p>', r.get_data(as_text=True)).group(1)
        bloqueos.append(f"| Escribir {valores['horas_min']} y {valores['horas_max']} h en el formulario | {aviso} | "
                        f"{r.status_code}, no se guarda |")

    informe = f"""# Borrador editable · desatasco C2 · {ahora:%d/%m/%Y %H:%M}

**Entrada:** desatasco (EJ-DES, 80 €) y desplazamiento (EJ-DSP, 25 €), franja normal, IVA 21 %. Propuesta fija,
sin Gemini: la misma que dio la IA el 8 de diciembre, con 0,5-1,5 horas adicionales.

**Pasos:** abrir el borrador, poner 0 horas adicionales (el precio del desatasco ya incluye la mano de obra) y
pulsar «Recalcular». El servidor vuelve a calcular el precio.

**Resultado esperado:** base de 105,00 € y 127,05 € con IVA.

## Antes y después de corregir las horas

| | Antes (horas de la IA: 0,5-1,5 h) | Después (0 h, corregido) |
|---|---|---|
| Total de las partidas | {coma(antes['partidas'])} € | {coma(despues['partidas'])} € |
| Sin IVA (mínimo-máximo) | {coma(antes['sin_iva'][0])}-{coma(antes['sin_iva'][1])} € | {coma(despues['sin_iva'][0])}-{coma(despues['sin_iva'][1])} € |
| Con IVA (mínimo-máximo) | {coma(antes['con_iva'][0])}-{coma(antes['con_iva'][1])} € | {coma(despues['con_iva'][0])}-{coma(despues['con_iva'][1])} € |

**{'CORRECTO' if despues['sin_iva'] == ['105.00', '105.00'] and despues['con_iva'][0] == '127.05' else 'NO COINCIDE'}:**
después de la corrección, base de {coma(despues['sin_iva'][0])} € y {coma(despues['con_iva'][0])} € con IVA.
PDF del presupuesto corregido: [desatasco-corregido.pdf](desatasco-corregido.pdf).

## Lo que no se puede emitir

| Caso | Qué indica la web | Descarga del PDF / guardado |
|---|---|---|
{chr(10).join(bloqueos)}
"""
    (salida / "resultado.md").write_text(informe, encoding="utf-8")
    print(informe, "\nGuardado en", salida)


if __name__ == "__main__":
    try:
        main()
    finally:
        shutil.rmtree(TEMPORAL, ignore_errors=True)
