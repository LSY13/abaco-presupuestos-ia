"""Cálculo del presupuesto: lo hace el código, no la IA.

Cada partida se separa en material y mano de obra. El recargo de la franja horaria se aplica a toda la mano de
obra (la incluida en las partidas y las horas extra). El mínimo usa las horas mínimas de la IA y el máximo las
máximas. Todo sin IVA y, aparte, con IVA.
"""


def redondear(x):
    return round(x + 1e-9, 2)


def calcular(propuesta, catalogo, tarifa, franja):
    precios = {p["codigo"]: p for p in catalogo}
    factor = 1 + tarifa["recargos"][franja] / 100
    precio_hora = tarifa["precio_hora"] * factor

    lineas = []
    fijo = 0.0  # importe de las partidas, igual en el mínimo y en el máximo
    for p in propuesta["partidas"]:
        partida = precios[p["codigo"]]
        unitario = (partida["precio"] - partida["mano_obra"]) + partida["mano_obra"] * factor
        importe = unitario * p["cantidad"]
        fijo += importe
        lineas.append({"codigo": p["codigo"], "descripcion": partida["descripcion"], "unidad": partida["unidad"],
                       "cantidad": p["cantidad"], "unitario": redondear(unitario), "importe": redondear(importe)})

    iva = tarifa["iva"] / 100
    extremos = {}
    for nombre, horas in (("minimo", propuesta["horas_min"]), ("maximo", propuesta["horas_max"])):
        base = fijo + horas * precio_hora
        extremos[nombre] = {"horas": horas, "mano_obra_extra": redondear(horas * precio_hora),
                            "base": redondear(base), "iva": redondear(base * iva), "total": redondear(base * (1 + iva))}

    return {"lineas": lineas, "precio_hora": redondear(precio_hora), "recargo": tarifa["recargos"][franja],
            "iva_pct": tarifa["iva"], **extremos}
