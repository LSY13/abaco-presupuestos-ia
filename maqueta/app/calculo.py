"""Cálculo del presupuesto: lo hace el código, no la IA.

Cada partida se separa en material y mano de obra. El recargo de la franja horaria se aplica a toda la mano de
obra (la incluida en las partidas y las horas extra). El mínimo usa las horas mínimas de la IA y el máximo las
máximas. Todo sin IVA y, aparte, con IVA.

Antes de emitir, revisar() comprueba que la propuesta tenga sentido (partidas del catálogo, cantidades y horas
válidas, mínimo no mayor que el máximo) y devuelve lo que hay que corregir.
"""


def redondear(x):
    return round(x + 1e-9, 2)


def revisar(propuesta, catalogo):
    """Lista de problemas que impiden emitir el presupuesto; vacía si todo está bien."""
    codigos = {p["codigo"] for p in catalogo}
    problemas = []
    partidas = propuesta.get("partidas") or []
    if not partidas:
        problemas.append("La propuesta está vacía: no tiene ninguna partida del catálogo.")
    for p in partidas:
        if p["codigo"] not in codigos:
            problemas.append(f"La partida {p['codigo']} no existe en el catálogo.")
        elif p["cantidad"] <= 0:
            problemas.append(f"La cantidad de la partida {p['codigo']} debe ser mayor que 0.")
    minimo, maximo = propuesta.get("horas_min", 0), propuesta.get("horas_max", 0)
    if minimo < 0 or maximo < 0:
        problemas.append("Las horas adicionales no pueden ser negativas.")
    if minimo > maximo:
        problemas.append(f"El rango está invertido: las horas mínimas ({minimo:g} h) son más que las máximas "
                         f"({maximo:g} h).")
    return problemas


def calcular(propuesta, catalogo, tarifa, franja):
    precios = {p["codigo"]: p for p in catalogo}
    factor = 1 + tarifa["recargos"][franja] / 100
    precio_hora = tarifa["precio_hora"] * factor

    lineas = []
    fijo = 0.0  # importe de las partidas, igual en el mínimo y en el máximo
    for p in propuesta["partidas"]:
        partida = precios.get(p["codigo"])
        if partida is None:  # código desconocido: revisar() lo señala y no se calcula
            continue
        material = partida["precio"] - partida["mano_obra"]
        mano_obra = partida["mano_obra"] * factor
        unitario = material + mano_obra
        importe = unitario * p["cantidad"]
        fijo += importe
        lineas.append({"codigo": p["codigo"], "descripcion": partida["descripcion"], "unidad": partida["unidad"],
                       "cantidad": p["cantidad"], "material": redondear(material), "mano_obra": redondear(mano_obra),
                       "unitario": redondear(unitario), "importe": redondear(importe)})

    iva = tarifa["iva"] / 100
    extremos = {}
    for nombre, horas in (("minimo", propuesta["horas_min"]), ("maximo", propuesta["horas_max"])):
        base = fijo + horas * precio_hora
        extremos[nombre] = {"horas": horas, "mano_obra_extra": redondear(horas * precio_hora),
                            "base": redondear(base), "iva": redondear(base * iva), "total": redondear(base * (1 + iva))}

    return {"lineas": lineas, "partidas": redondear(fijo), "precio_hora": redondear(precio_hora), "recargo": tarifa["recargos"][franja],
            "iva_pct": tarifa["iva"], **extremos}
