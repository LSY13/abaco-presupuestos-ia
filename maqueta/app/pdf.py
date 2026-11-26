"""Presupuesto en PDF con fpdf2, a partir de los mismos datos que se ven en pantalla."""
from datetime import date, timedelta

from fpdf import FPDF

AZUL = (31, 95, 139)


def euros(x):
    return f"{x:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def generar(numero, empresa, validez_dias, propuesta, c, franja, hoy=None):
    hoy = hoy or date.today()
    pdf = FPDF(format="A4")
    pdf.core_fonts_encoding = "windows-1252"  # incluye € y las letras del castellano
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    ancho = pdf.epw

    # Cabecera: datos del autónomo y del presupuesto
    pdf.set_font("Helvetica", "B", 15)
    pdf.set_text_color(*AZUL)
    pdf.cell(ancho, 8, empresa["nombre"], new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=9)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(ancho, 5, f"NIF {empresa['nif']} · Tel. {empresa['telefono']} · {empresa['email']}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(ancho, 7, f"Presupuesto {numero}", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=9)
    fin = hoy + timedelta(days=validez_dias)
    pdf.cell(ancho, 5, f"Fecha: {hoy:%d/%m/%Y} · Válido hasta el {fin:%d/%m/%Y} ({validez_dias} días)",
             new_x="LMARGIN", new_y="NEXT")
    pdf.cell(ancho, 5, f"Franja horaria: {franja} (recargo {c['recargo']:g} % sobre la mano de obra)",
             new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(ancho, 5, "Trabajo", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=9)
    pdf.multi_cell(ancho, 5, propuesta["diagnostico"], align="L", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Tabla de partidas
    filas = [["Partida", "Cantidad", "Precio ud.", "Importe"]]
    for l in c["lineas"]:
        filas.append([f"{l['codigo']} · {l['descripcion']}", f"{l['cantidad']:g} {l['unidad']}",
                      euros(l["unitario"]), euros(l["importe"])])
    filas.append([f"Mano de obra adicional ({euros(c['precio_hora'])}/h)",
                  f"{c['minimo']['horas']:g}-{c['maximo']['horas']:g} h", "",
                  f"{euros(c['minimo']['mano_obra_extra'])} - {euros(c['maximo']['mano_obra_extra'])}"])
    pdf.set_font("Helvetica", size=9)
    with pdf.table(col_widths=(95, 25, 30, 40), text_align=("LEFT", "CENTER", "RIGHT", "RIGHT"),
                   headings_style=_cabecera()) as tabla:
        for fila in filas:
            r = tabla.row()
            for dato in fila:
                r.cell(dato)
    pdf.ln(4)

    # Totales
    with pdf.table(col_widths=(70, 60, 60), text_align=("LEFT", "RIGHT", "RIGHT"), headings_style=_cabecera()) as tabla:
        for fila in (["", "Mínimo", "Máximo"],
                     ["Total sin IVA", euros(c["minimo"]["base"]), euros(c["maximo"]["base"])],
                     [f"IVA ({c['iva_pct']:g} %)", euros(c["minimo"]["iva"]), euros(c["maximo"]["iva"])],
                     ["TOTAL CON IVA", euros(c["minimo"]["total"]), euros(c["maximo"]["total"])]):
            r = tabla.row()
            for dato in fila:
                r.cell(dato)
    pdf.ln(4)

    pdf.set_font("Helvetica", size=8)
    pdf.multi_cell(ancho, 4, "El precio está asegurado dentro de este rango mientras no cambien las condiciones del "
                   "trabajo (por ejemplo, si hay más o menos trabajo del que se describió).", new_x="LMARGIN", new_y="NEXT")
    if propuesta.get("dudas"):
        pdf.ln(2)
        pdf.multi_cell(ancho, 4, "A comprobar en la visita: " + "; ".join(propuesta["dudas"]), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(90, 90, 90)
    pdf.multi_cell(ancho, 4, "Presupuesto generado con ayuda de IA y revisado por el profesional.",
                   new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())


def _cabecera():
    from fpdf.fonts import FontFace
    return FontFace(emphasis="BOLD", color=(255, 255, 255), fill_color=AZUL)
