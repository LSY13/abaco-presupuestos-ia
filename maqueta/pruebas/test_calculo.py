"""Pruebas del cálculo del precio (fase 3) y de la página Mi tarifa."""
import json
import shutil
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "app"))
import app as modulo  # noqa: E402
import calculo  # noqa: E402

CATALOGO = [{"codigo": "ICA010", "descripcion": "Termo", "unidad": "ud", "precio": 263.16, "mano_obra": 33.81},
            {"codigo": "IFI006", "descripcion": "Tubería", "unidad": "m", "precio": 4.46, "mano_obra": 1.57}]
TARIFA = {"precio_hora": 25.52, "iva": 21, "recargos": {"normal": 0, "tarde": 25}}
PROPUESTA = {"partidas": [{"codigo": "ICA010", "cantidad": 1}, {"codigo": "IFI006", "cantidad": 2}],
             "horas_min": 1, "horas_max": 2}


def test_franja_normal_sin_recargo():
    c = calculo.calcular(PROPUESTA, CATALOGO, TARIFA, "normal")
    # partidas: 263,16 + 2 × 4,46 = 272,08 · horas: 25,52 (mín) y 51,04 (máx)
    assert c["minimo"]["base"] == 297.60 and c["maximo"]["base"] == 323.12
    assert c["minimo"]["iva"] == 62.50 and c["minimo"]["total"] == 360.10
    assert c["maximo"]["total"] == 390.98


def test_recargo_solo_sobre_mano_de_obra():
    c = calculo.calcular(PROPUESTA, CATALOGO, TARIFA, "tarde")
    termo = c["lineas"][0]
    # material 229,35 sin recargo + mano de obra 33,81 × 1,25 = 271,61
    assert termo["unitario"] == 271.61
    assert c["precio_hora"] == 31.90  # 25,52 × 1,25
    assert c["minimo"]["base"] > calculo.calcular(PROPUESTA, CATALOGO, TARIFA, "normal")["minimo"]["base"]


def test_sin_partidas_ni_horas_da_cero():
    c = calculo.calcular({"partidas": [], "horas_min": 0, "horas_max": 0}, CATALOGO, TARIFA, "normal")
    assert c["minimo"]["total"] == 0 and c["maximo"]["total"] == 0


@pytest.fixture
def cliente_con_datos(tmp_path, monkeypatch):
    copia = tmp_path / "datos"
    shutil.copytree(RAIZ / "datos", copia)
    monkeypatch.setattr(modulo, "DATOS", copia)
    monkeypatch.setattr(modulo, "SUBIDAS", tmp_path / "subidas")
    modulo.app.config["TESTING"] = True
    return modulo.app.test_client(), copia


def formulario(copia, **cambios):
    t = json.loads((copia / "tarifa.json").read_text(encoding="utf-8"))
    datos = {"precio_hora": t["precio_hora"], "validez_dias": t["validez_dias"],
             **{f"recargo_{f}": v for f, v in t["recargos"].items()},
             **{f"empresa_{k}": v for k, v in t["empresa"].items()}}
    for p in json.loads((copia / "partidas.json").read_text(encoding="utf-8")):
        datos[f"precio_{p['codigo']}"], datos[f"mo_{p['codigo']}"] = p["precio"], p["mano_obra"]
    datos.update(cambios)
    return datos


def test_tarifa_se_guarda(cliente_con_datos):
    cliente, copia = cliente_con_datos
    r = cliente.post("/tarifa", data=formulario(copia, precio_hora="30,5", precio_ICA010="300"))
    assert "Tarifa guardada" in r.get_data(as_text=True)
    assert json.loads((copia / "tarifa.json").read_text(encoding="utf-8"))["precio_hora"] == 30.5
    termo = next(p for p in json.loads((copia / "partidas.json").read_text(encoding="utf-8")) if p["codigo"] == "ICA010")
    assert termo["precio"] == 300 and termo["origen"] == "Precio propio del autónomo"


def test_tarifa_rechaza_valores_malos(cliente_con_datos):
    cliente, copia = cliente_con_datos
    antes = (copia / "tarifa.json").read_text(encoding="utf-8")
    assert cliente.post("/tarifa", data=formulario(copia, precio_hora="-3")).status_code == 400
    assert cliente.post("/tarifa", data=formulario(copia, precio_hora="abc")).status_code == 400
    r = cliente.post("/tarifa", data=formulario(copia, mo_ICA010="999"))
    assert r.status_code == 400 and "no puede ser mayor" in r.get_data(as_text=True)
    assert (copia / "tarifa.json").read_text(encoding="utf-8") == antes


def test_tarifa_guarda_empresa_y_validez(cliente_con_datos):
    cliente, copia = cliente_con_datos
    cliente.post("/tarifa", data=formulario(copia, empresa_nombre="Fontanería Pérez", validez_dias="21"))
    t = json.loads((copia / "tarifa.json").read_text(encoding="utf-8"))
    assert t["empresa"]["nombre"] == "Fontanería Pérez" and t["validez_dias"] == 21
    assert cliente.post("/tarifa", data=formulario(copia, validez_dias="0")).status_code == 400
    assert cliente.post("/tarifa", data=formulario(copia, empresa_nif="  ")).status_code == 400
