"""Pruebas del borrador editable (segunda fase): servicio cerrado, recargo, propuestas inválidas y corrección de horas.

Con datos fijos: no llama a Gemini. Ejecutar desde maqueta/: python -m pytest pruebas
"""
import json
import shutil
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "app"))
import app as modulo  # noqa: E402
import calculo  # noqa: E402

CATALOGO = json.loads((RAIZ / "datos" / "partidas.json").read_text(encoding="utf-8"))
TARIFA = json.loads((RAIZ / "datos" / "tarifa.json").read_text(encoding="utf-8"))
DESATASCO = [{"codigo": "EJ-DES", "cantidad": 1, "motivo": "Desatascar el inodoro"},
             {"codigo": "EJ-DSP", "cantidad": 1, "motivo": "Ir al domicilio"}]


def test_servicio_cerrado_desatasco():
    """Prueba 1 de Pablo: desatasco de 80 € y viaje de 25 €, sin trabajo extra."""
    c = calculo.calcular({"partidas": DESATASCO, "horas_min": 0, "horas_max": 0}, CATALOGO, TARIFA, "normal")
    assert [l["importe"] for l in c["lineas"]] == [80.00, 25.00]
    assert c["partidas"] == 105.00 and c["minimo"]["base"] == 105.00 and c["maximo"]["base"] == 105.00
    assert c["minimo"]["total"] == 127.05


def test_recargo_de_tarde_solo_sobre_mano_de_obra():
    """Prueba 2 de Pablo: partida de 100 € con 40 € de mano de obra y recargo del 25 %."""
    catalogo = [{"codigo": "X", "descripcion": "Partida ficticia", "unidad": "ud", "precio": 100, "mano_obra": 40}]
    tarifa = {"precio_hora": 25.52, "iva": 21, "recargos": {"tarde": 25}}
    c = calculo.calcular({"partidas": [{"codigo": "X", "cantidad": 1}], "horas_min": 0, "horas_max": 0},
                         catalogo, tarifa, "tarde")
    linea = c["lineas"][0]
    assert linea["material"] == 60.00 and linea["mano_obra"] == 50.00
    assert c["minimo"]["base"] == 110.00  # no 125 €


@pytest.mark.parametrize("propuesta, aviso", [
    ({"partidas": DESATASCO, "horas_min": -1, "horas_max": 1}, "no pueden ser negativas"),
    ({"partidas": DESATASCO, "horas_min": 2, "horas_max": 1}, "rango está invertido"),
    ({"partidas": [{"codigo": "NO-EXISTE", "cantidad": 1}], "horas_min": 0, "horas_max": 0}, "no existe en el catálogo"),
    ({"partidas": [], "horas_min": 0, "horas_max": 0}, "está vacía"),
    ({"partidas": [{"codigo": "EJ-DES", "cantidad": 0}], "horas_min": 0, "horas_max": 0}, "mayor que 0"),
])
def test_propuesta_invalida_indica_que_corregir(propuesta, aviso):
    """Prueba 3 de Pablo: horas negativas, mínimo mayor que el máximo y partida desconocida (y vacía o a cero)."""
    problemas = calculo.revisar(propuesta, CATALOGO)
    assert any(aviso in p for p in problemas), problemas


def test_propuesta_correcta_no_tiene_problemas():
    assert calculo.revisar({"partidas": DESATASCO, "horas_min": 0, "horas_max": 1}, CATALOGO) == []


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    copia = tmp_path / "datos"
    shutil.copytree(RAIZ / "datos", copia)
    monkeypatch.setattr(modulo, "DATOS", copia)
    monkeypatch.setattr(modulo, "SUBIDAS", tmp_path / "subidas")
    modulo.app.config["TESTING"] = True
    return modulo.app.test_client()


def preparar(cliente, monkeypatch, propuesta):
    """Recorre la web hasta la propuesta con una respuesta fija de la IA."""
    base = {"diagnostico": "Inodoro atascado", "confianza": "media", "dudas": [], "modelo": "falso"}
    monkeypatch.setattr(modulo.ia, "pedir_propuesta", lambda *a, **k: {**base, **propuesta})
    cliente.post("/empezar", data={"descripcion": "1", "franja": "normal"})
    cliente.post("/paso/0", data={"descripcion": "El inodoro está atascado"})
    cliente.post("/analizar")


def test_corregir_horas_recalcula_el_desatasco(cliente, monkeypatch):
    """La IA suma 0,5-1,5 h a un desatasco que ya incluye la mano de obra; el profesional las quita."""
    preparar(cliente, monkeypatch, {"partidas": DESATASCO, "horas_min": 0.5, "horas_max": 1.5})
    html = cliente.get("/propuesta").get_data(as_text=True)
    assert "117.76 €" in html and "143.28 €" in html  # sin IVA, con las horas de la IA
    r = cliente.post("/propuesta/horas", data={"horas_min": "0", "horas_max": "0"})
    html = r.get_data(as_text=True)
    assert r.status_code == 200 and "Horas corregidas" in html and "La IA propuso 0.5–1.5 h" in html
    assert "105.00 €" in html and "127.05 €" in html
    assert cliente.get("/presupuesto.pdf").mimetype == "application/pdf"


def test_horas_mal_escritas_no_se_guardan(cliente, monkeypatch):
    preparar(cliente, monkeypatch, {"partidas": DESATASCO, "horas_min": 0, "horas_max": 1})
    for datos, aviso in (({"horas_min": "-1", "horas_max": "1"}, "no pueden ser negativas"),
                         ({"horas_min": "2", "horas_max": "1"}, "no pueden ser más que las máximas"),
                         ({"horas_min": "abc", "horas_max": "1"}, "con números")):
        r = cliente.post("/propuesta/horas", data=datos)
        assert r.status_code == 400 and aviso in r.get_data(as_text=True)
    html = cliente.get("/propuesta").get_data(as_text=True)
    assert 'name="horas_min" value="0"' in html and 'name="horas_max" value="1"' in html


@pytest.mark.parametrize("propuesta", [
    {"partidas": [], "horas_min": 0, "horas_max": 0},
    {"partidas": DESATASCO, "horas_min": 2, "horas_max": 1},
])
def test_no_se_descarga_pdf_vacio_o_invertido(cliente, monkeypatch, propuesta):
    preparar(cliente, monkeypatch, propuesta)
    html = cliente.get("/propuesta").get_data(as_text=True)
    assert "Antes de emitir, corrige" in html and "desactivado" in html
    r = cliente.get("/presupuesto.pdf")
    assert r.status_code == 409 and r.mimetype == "text/html"
    assert "No se puede descargar el PDF" in r.get_data(as_text=True)
