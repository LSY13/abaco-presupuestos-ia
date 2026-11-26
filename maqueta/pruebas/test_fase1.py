"""Pruebas del recorrido de la web (fases 1-2), sin llamar a la IA de verdad. Ejecutar desde maqueta/: python -m pytest pruebas"""
import io
import struct
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
import app as modulo  # noqa: E402


def mp4_de(segundos):
    """Bytes mínimos de un MP4 con la caja 'mvhd' (versión 0, escala 1000) que marca esa duración."""
    mvhd = b"mvhd" + bytes(4) + struct.pack(">IIII", 0, 0, 1000, int(segundos * 1000))
    return struct.pack(">I", len(mvhd) + 4) + mvhd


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

    r = cliente.post("/paso/1", data={"video": (io.BytesIO(mp4_de(4)), "c.mp4")}, content_type="multipart/form-data")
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


def test_rechaza_video_largo_o_ilegible(cliente):
    cliente.post("/empezar", data={"video": "1", "franja": "normal"})
    r = cliente.post("/paso/0", data={"video": (io.BytesIO(mp4_de(9)), "largo.mp4")}, content_type="multipart/form-data")
    assert "dura 9.0 s" in r.get_data(as_text=True)
    r = cliente.post("/paso/0", data={"video": (io.BytesIO(b"no es un video"), "roto.mp4")},
                     content_type="multipart/form-data")
    assert "No se ha podido leer la duración" in r.get_data(as_text=True)


def test_analizar_muestra_propuesta(cliente, monkeypatch):
    falsa = {"diagnostico": "Termo con fuga en la válvula", "confianza": "media", "horas_min": 1.5, "horas_max": 2.5,
             "dudas": ["Comprobar la presión"], "partidas": [{"codigo": "ICA010", "cantidad": 1, "motivo": "Sustituir"}], "modelo": "falso"}
    monkeypatch.setattr(modulo.ia, "pedir_propuesta", lambda *a, **k: falsa)
    cliente.post("/empezar", data={"descripcion": "1", "franja": "normal"})
    cliente.post("/paso/0", data={"descripcion": "El termo pierde agua por abajo"})
    r = cliente.post("/analizar")
    assert r.headers["Location"].endswith("/propuesta")
    html = cliente.get("/propuesta").get_data(as_text=True)
    assert "Termo con fuga" in html and "Termo eléctrico de 75 l" in html and "Comprobar la presión" in html
    assert "364.74 €" in html and "395.62 €" in html  # total con IVA mínimo y máximo (franja normal)
    r = cliente.get("/presupuesto.pdf")
    assert r.status_code == 200 and r.mimetype == "application/pdf" and r.data.startswith(b"%PDF")
    assert "attachment" in r.headers["Content-Disposition"] and "presupuesto-P-" in r.headers["Content-Disposition"]


def test_fallo_de_la_ia_se_explica(cliente, monkeypatch):
    def rompe(*a, **k):
        raise RuntimeError("cuota agotada")
    monkeypatch.setattr(modulo.ia, "pedir_propuesta", rompe)
    cliente.post("/empezar", data={"descripcion": "1", "franja": "normal"})
    cliente.post("/paso/0", data={"descripcion": "El termo pierde agua por abajo"})
    r = cliente.post("/analizar")
    assert r.status_code == 502 and "La IA no ha podido responder" in r.get_data(as_text=True)
