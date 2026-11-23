"""Pruebas del recorrido de la fase 1 (sin IA). Ejecutar desde maqueta/: python -m pytest pruebas"""
import io
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
import app as modulo  # noqa: E402


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    monkeypatch.setattr(modulo, "SUBIDAS", tmp_path)
    modulo.app.config["TESTING"] = True
    return modulo.app.test_client()


def test_inicio_muestra_aviso_ia(cliente):
    r = cliente.get("/")
    assert r.status_code == 200
    assert "inteligencia artificial" in r.get_data(as_text=True)


def test_sin_eleccion_da_error(cliente):
    r = cliente.post("/empezar", data={"franja": "normal"})
    assert r.status_code == 400


def test_recorrido_completo(cliente, tmp_path):
    r = cliente.post("/empezar", data={"fotos": "1", "video": "1", "descripcion": "1", "franja": "tarde"})
    assert r.headers["Location"].endswith("/paso/0")

    fotos = [(io.BytesIO(b"x"), "a.jpg"), (io.BytesIO(b"y"), "b.png")]
    r = cliente.post("/paso/0", data={"fotos": fotos}, content_type="multipart/form-data")
    assert r.headers["Location"].endswith("/paso/1")

    r = cliente.post("/paso/1", data={"video": (io.BytesIO(b"v"), "c.mp4")}, content_type="multipart/form-data")
    assert r.headers["Location"].endswith("/paso/2")

    r = cliente.post("/paso/2", data={"descripcion": "El termo pierde agua por abajo"})
    assert r.headers["Location"].endswith("/resumen")

    html = cliente.get("/resumen").get_data(as_text=True)
    assert "El termo pierde agua" in html and "recargo 25 %" in html
    guardados = sorted(p.name for p in tmp_path.rglob("*") if p.is_file())
    assert guardados == ["fotos-1.jpg", "fotos-2.png", "video-1.mp4"]


def test_rechaza_formato_y_exceso(cliente):
    cliente.post("/empezar", data={"fotos": "1", "franja": "normal"})
    r = cliente.post("/paso/0", data={"fotos": (io.BytesIO(b"x"), "virus.exe")}, content_type="multipart/form-data")
    assert "Formato no admitido" in r.get_data(as_text=True)
    cinco = [(io.BytesIO(b"x"), f"{i}.jpg") for i in range(5)]
    r = cliente.post("/paso/0", data={"fotos": cinco}, content_type="multipart/form-data")
    assert "Como máximo 4" in r.get_data(as_text=True)
