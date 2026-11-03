#!/usr/bin/env python3
"""Genera los agentes de la secretaria a partir del perfil aprobado.

Uso: python generar_agentes.py ruta/perfil-negocio.md [--salida .claude/agents/]

Lee «agentes:» del perfil, toma cada plantilla de assets/agentes/ y reemplaza
los marcadores {{...}} con los datos del perfil. Solo genera los agentes
listados. No toca archivos fuera de la carpeta de salida.
"""
import argparse
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PLANTILLAS = AQUI.parent / "assets" / "agentes"
REGLAS = AQUI.parent / "reference" / "reglas-fijas.md"


def leer_claves(texto):
    return {m.group(1): m.group(2).strip()
            for m in re.finditer(r"^- ([a-z_0-9]+):\s*(.*)$", texto, re.M)}


def seccion(texto, titulo):
    m = re.search(rf"## {re.escape(titulo)}\n(.*?)(?=\n## |\n---|\Z)", texto, re.S)
    return m.group(1).strip() if m else ""


def adaptar_dueno(texto, genero):
    """Convierte «quien dirige el negocio» / «el dueño» a la forma correcta según el género."""
    g = genero.lower()
    if g == "hombre":
        rep = [("de quien dirige el negocio", "del dueño"), ("a quien dirige el negocio", "al dueño"),
               ("Quien dirige el negocio", "El dueño"), ("quien dirige el negocio", "el dueño")]
    elif g == "mujer":
        rep = [("de quien dirige el negocio", "de la dueña"), ("a quien dirige el negocio", "a la dueña"),
               ("Quien dirige el negocio", "La dueña"), ("quien dirige el negocio", "la dueña"),
               ("del dueño", "de la dueña"), ("al dueño", "a la dueña"),
               ("El dueño", "La dueña"), ("el dueño", "la dueña")]
    else:
        rep = [("del dueño", "de quien dirige el negocio"), ("al dueño", "a quien dirige el negocio"),
               ("El dueño", "Quien dirige el negocio"), ("el dueño", "quien dirige el negocio")]
    for x, y in rep:
        texto = re.sub(r"(?<![\wáéíóúñ])" + re.escape(x) + r"(?![\wáéíóúñ])", y, texto)
    return texto


def bloque_reglas():
    t = REGLAS.read_text(encoding="utf-8")
    m = re.search(r"<!-- INICIO-REGLAS -->\n(.*?)<!-- FIN-REGLAS -->", t, re.S)
    return m.group(1).strip()


USA = {"whatsapp": ["whatsapp"], "redactor": ["correo", "whatsapp"], "presupuestos": ["hojas_de_calculo"],
       "analista-excel": ["hojas_de_calculo"], "finanzas": ["hojas_de_calculo"], "inventario": ["hojas_de_calculo"],
       "agenda": ["calendario"], "organizador": ["pendientes_y_documentos", "hojas_de_calculo"],
       "seguimiento-clientes": ["hojas_de_calculo", "whatsapp"], "investigador": []}


def herramientas(c, agente=None):
    partes = []
    for k, etiqueta in [("whatsapp", "WhatsApp"), ("hojas_de_calculo", "hojas de cálculo"),
                        ("correo", "correo"), ("calendario", "calendario"),
                        ("pendientes_y_documentos", "pendientes y documentos")]:
        if agente in USA and k not in USA[agente]:
            continue
        v = c.get(k, "")
        if k == "whatsapp" and v.lower().startswith(("api", "whatsapp de empresa")):
            v = "WhatsApp de empresa con conexión especial"
        if v and v.lower() not in ("no aplica", "ninguna", "ninguno", "no tocar"):
            partes.append(f"{etiqueta}: {v}")
    return "; ".join(partes) or "solo archivos que suba el dueño"


def estado_conector(texto, palabra):
    """Estado (2.ª columna) de la fila de la tabla de conectores que nombra `palabra`."""
    for linea in texto.splitlines():
        if linea.startswith("|") and palabra in linea.lower():
            celdas = [x.strip() for x in linea.strip("|").split("|")]
            if len(celdas) >= 2 and celdas[1].lower() not in ("estado", "---"):
                return celdas[1].lower()
    return ""


def condiciones(c, texto, autonomia, limites):
    opts = {int(x) for x in re.findall(r"\d+", c.get("opciones_elegidas", ""))}
    sin_escribir = bool(re.search(r"no (se |le |les |me )?(escrib|contact|mand|env|respond)", limites.lower()))
    rubro = c.get("rubro", "").lower()
    cond = {
        "correo": 2 in opts,
        "mensajes": 3 in opts,
        "borradores": 3 in opts and not sin_escribir,
        "docs": 12 in opts,
        "ventas": bool(re.search(r"cotiz|venta|vend|presupuest|pedido|monto|honorario|s/|\$", (c.get("caso_de_prueba", "") + " " + c.get("rubro", "") + " " + c.get("hojas_de_calculo", "")).lower())),
        "cal_conectado": estado_conector(texto, "calendario").startswith("conectado") and "otra cuenta" not in estado_conector(texto, "calendario"),
        "agenda_interno": autonomia == "prepara-y-agenda-interno",
        "docs_sin_legal": 12 in opts and not bool(re.search(r"abogad|legal|jur[ií]dic|notar", rubro)),
        "impuesto_pendiente": c.get("impuesto", "por confirmar").lower().startswith("por confirmar"),
        "ganancia": bool(re.search(r"\d+\s*%|costo|ganancia|margen", c.get("ganancia", "") + " " + c.get("margen", ""))),
        "es_contador": bool(re.search(r"contad|contabil|tribut", rubro)),
        "legal": bool(re.search(r"abogad|legal|jur[ií]dic|notar", rubro)),
        "sin_escribir": sin_escribir,
    }
    return cond


def filtrar_lineas(contenido, cond):
    """Quita las líneas marcadas {?cond} o {?!cond} cuya condición no se cumple."""
    salida = []
    for linea in contenido.split("\n"):
        m = re.match(r"^(\s*(?:- )?)\{\?(!?)([a-z_]+)\}\s*(.*)$", linea)
        if not m:
            salida.append(linea); continue
        pref, neg, nombre, resto = m.groups()
        ok = cond.get(nombre, False)
        if neg: ok = not ok
        if ok:
            salida.append(pref + resto)
    return "\n".join(salida)


def agentes_lista(c):
    return [x.strip() for x in c.get("agentes", "").split(",") if x.strip()]


def vinetas_negocio(c, agente):
    """Dos o tres viñetas propias del negocio, sacadas del perfil (caso real, impuesto, moneda, límites)."""
    v = []
    caso = c.get("caso_de_prueba", "").strip().rstrip(".")
    tarea1 = c.get("tarea_1", "").lower()
    rel = {"whatsapp": ("whatsapp", "mensaje"), "whatsapp-app": ("whatsapp", "mensaje"), "redactor": ("correo", "mensaje", "documento", "redact"),
           "presupuestos": ("presupuesto", "cotiz"), "analista-excel": ("excel", "hoja"), "finanzas": ("gasto", "ingreso", "cobr"),
           "inventario": ("inventario", "stock", "repuesto"), "agenda": ("agenda", "cita", "recordatorio", "plazo"),
           "organizador": ("pendiente",), "seguimiento-clientes": ("seguimiento", "cliente", "alumno", "socio", "paciente"), "investigador": ("buscar", "investig")}
    if caso and (any(k in tarea1 or k in caso.lower() for k in rel.get(agente, ())) or len(agentes_lista(c)) <= 3):
        v.append(f"- Caso real de este negocio, que marca el nivel de detalle que se espera: «{caso}».")
    imp = c.get("impuesto", "")
    if agente in ("finanzas", "analista-excel", "inventario") and imp and imp.lower() not in ("no aplica", "por confirmar"):
        v.append(f"- Impuesto del negocio: {imp}. Lo aplicas exactamente así, sin cambiarlo.")
    if agente == "presupuestos":
        g = c.get("ganancia", "")
        if g and not g.lower().startswith(("no aplica", "por confirmar")):
            v.append(f"- Cómo calcula su precio: {g}.")
        elif g.lower().startswith("no aplica"):
            v.append("- Tiene precios fijos: no calculas ganancia, usas el precio que da quien dirige el negocio.")
    if agente == "inventario" and c.get("criterio_de_reposicion", "").lower() not in ("", "no aplica", "por confirmar"):
        v.append(f"- Criterio de reposición: {c['criterio_de_reposicion']}.")
    lim = (c.get("_limites", "") or "").lower()
    if agente in ("redactor", "whatsapp", "whatsapp-app") and not re.search(r"no (se |le |les |me )?(escrib|contact|mand|env|respond)", lim) and c.get("firma_mensajes", "").lower() not in ("", "no aplica", "por confirmar"):
        trato = c.get("trato_con_clientes", "usted").strip().lower()
        trato = "tú" if trato == "tu" else trato
        v.append(f"- Los mensajes a clientes van de {trato} y firmados «{c['firma_mensajes']}».")
    if agente == "agenda" and c.get("horario", "").lower() not in ("", "no aplica", "por confirmar"):
        v.append(f"- Horario de trabajo: {c['horario']}. Propones horas solo dentro de ese horario.")
    return "\n".join(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("perfil")
    ap.add_argument("--salida", default=".claude/agents")
    a = ap.parse_args()

    texto = Path(a.perfil).read_text(encoding="utf-8")
    c = leer_claves(texto)
    agentes = [x.strip() for x in c.get("agentes", "").split(",") if x.strip()]
    if not agentes:
        print("El perfil no tiene agentes en «agentes:»"); return 1

    limites = seccion(texto, "Límites de quien dirige el negocio") or seccion(texto, "Límites del dueño") or seccion(texto, "Límites de la dueña") or "- ninguno por ahora"
    tarea_medida = c.get("tarea_a_medida", "ninguna")
    nombre_medida = c.get("nombre_a_medida", "ninguno").strip()
    valores = {
        "NOMBRE_SECRETARIA": c.get("nombre_secretaria", "Secretaria"),
        "NEGOCIO": c.get("negocio", "el negocio"),
        "RUBRO": c.get("rubro", ""),
        "PAIS": c.get("pais", ""),
        "MONEDA": c.get("moneda", ""),
        "DUENO": c.get("dueno", "el dueño"),
        "EL_DUENO_MAY": {"mujer": "La dueña", "hombre": "El dueño"}.get(c.get("genero", "").lower(), "Quien dirige el negocio"),
        "EL_DUENO": {"mujer": "la dueña", "hombre": "el dueño"}.get(c.get("genero", "").lower(), "quien dirige el negocio"),
        "HORARIO": (lambda h: "no indicado (no hace falta para sus tareas)" if h.lower().startswith(("no aplica", "por confirmar")) else h)(c.get("horario", "horario de oficina")),
        "FRASE_HORARIO": "" if c.get("horario", "no aplica").lower().startswith(("no aplica", "por confirmar")) else f" Su horario es {c.get('horario')}.",
        "TRATAMIENTO": "usted" if c.get("tratamiento") == "usted" else "tú",
        "FORMALIDAD": {"cercana": "cercano y cálido", "profesional": "profesional y breve",
                       "formal": "formal", "directa": "directo, sin rodeos"}.get(
                           c.get("formalidad", "profesional"), "profesional y breve"),
        "IMPUESTO": c.get("impuesto", "por confirmar"),
        "LISTA_PRECIOS": c.get("lista_de_precios", "ninguna"),
        "AUTONOMIA": ("solo-prepara" if c.get("autonomia", "solo-prepara") == "prepara-y-envia-rutina" and c.get("whatsapp", "").lower().startswith(("app", "con archivos")) else c.get("autonomia", "solo-prepara")),
        "HERRAMIENTAS": herramientas(c),
        "LIMITES": limites,
        "NOTA_DIAS": "",
        "DIAS_SIN_RESPUESTA": c.get("dias_sin_respuesta", "3"),
        "TRATO_CLIENTES": (lambda v: "usted (por defecto; confírmalo en la primera redacción)" if not v or v.lower().startswith("por confirmar") else ("tú" if v.strip().lower() == "tu" else v))(c.get("trato_con_clientes", "")),
        "FIRMA": (lambda v: "[quien firma]" if not v or v.lower().startswith("por confirmar") else v)(c.get("firma_mensajes", "")),
        "REGLAS_FIJAS": adaptar_dueno(bloque_reglas(), c.get("genero", "")),
        "TAREA_A_MEDIDA": tarea_medida,
        "TITULO_A_MEDIDA": nombre_medida.replace("-", " ").capitalize() if nombre_medida != "ninguno" else "Tarea a medida",
        "DESCRIPCION_A_MEDIDA": f"Agente a medida para: {tarea_medida.rstrip('. ')}. Úsalo cuando el dueño pida eso o algo parecido.",
        "NUNCA_A_MEDIDA": "- Lo que pueda enviar, pagar, borrar o afectar a terceros sin permiso del dueño.",
        "ENTREGA_A_MEDIDA": "Resumen corto + archivo si corresponde, diciendo qué quedó por confirmar.",
    }

    cond = condiciones(c, texto, valores["AUTONOMIA"], limites)
    c["_limites"] = limites
    cosas = [t for k, t in [("correo", "correos"), ("mensajes", "mensajes a clientes"),
                            ("docs", "actas, resúmenes, propuestas y contratos simples")] if cond[k]]
    valores["COSAS_REDACTOR"] = ", ".join(cosas[:-1]) + (" y " if len(cosas) > 1 else "") + cosas[-1] if cosas else "textos"
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    generados, faltantes = [], []
    for ag in agentes:
        app_normal = c.get("whatsapp", "").lower().startswith(("app", "con archivos"))
        src = PLANTILLAS / ("whatsapp-app.md" if ag == "whatsapp" and app_normal else f"{ag}.md")
        if not src.exists():
            faltantes.append(ag); continue
        contenido = filtrar_lineas(src.read_text(encoding="utf-8"), cond)
        valores["HERRAMIENTAS"] = herramientas(c, ag)
        valores["VINETAS_NEGOCIO"] = vinetas_negocio(c, ag)
        for k, v in valores.items():
            contenido = contenido.replace("{{" + k + "}}", v)
        contenido = adaptar_dueno(contenido, c.get("genero", ""))
        pendientes = re.findall(r"\{\{([A-Z_]+)\}\}", contenido)
        nombre_archivo = ag
        if ag == "a-medida" and nombre_medida != "ninguno":
            nombre_archivo = nombre_medida
            contenido = contenido.replace("name: a-medida", f"name: {nombre_medida}", 1)
        contenido = re.sub(r"^name: (?!secretaria-)", "name: secretaria-", contenido, count=1, flags=re.M)
        if "(Rellena" in contenido or "(2–3 líneas" in contenido or "(Qué archivo" in contenido:
            pendientes.append("TEXTO-GUIA")
        destino = salida / f"secretaria-{nombre_archivo}.md"
        destino.write_text(contenido, encoding="utf-8")
        generados.append((destino, pendientes))

    for d, p in generados:
        print(f"creado  {d}" + (f"   (revisar marcadores: {', '.join(p)})" if p else ""))
    for f in faltantes:
        print(f"ERROR   no existe plantilla para «{f}» en {PLANTILLAS}")
    if "a-medida" in agentes:
        print(f"\nNOTA    secretaria-{nombre_medida if nombre_medida != 'ninguno' else 'a-medida'}.md tiene texto guía entre paréntesis: edítalo con lo que el dueño describió y muéstraselo antes de usarlo.")
    return 1 if faltantes else 0


if __name__ == "__main__":
    sys.exit(main())
