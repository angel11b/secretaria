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


def bloque_reglas():
    t = REGLAS.read_text(encoding="utf-8")
    m = re.search(r"<!-- INICIO-REGLAS -->\n(.*?)<!-- FIN-REGLAS -->", t, re.S)
    return m.group(1).strip()


def herramientas(c):
    partes = []
    for k, etiqueta in [("whatsapp", "WhatsApp"), ("hojas_de_calculo", "hojas de cálculo"),
                        ("correo", "correo"), ("calendario", "calendario"),
                        ("pendientes_y_documentos", "pendientes y documentos")]:
        v = c.get(k, "")
        if v and v.lower() not in ("no aplica", "ninguna", "ninguno", "no tocar"):
            partes.append(f"{etiqueta}: {v}")
    return "; ".join(partes) or "solo archivos que suba el dueño"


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

    limites = seccion(texto, "Límites del dueño") or "- ninguno por ahora"
    tarea_medida = c.get("tarea_a_medida", "ninguna")
    nombre_medida = c.get("nombre_a_medida", "ninguno").strip()
    valores = {
        "NOMBRE_SECRETARIA": c.get("nombre_secretaria", "Secretaria"),
        "NEGOCIO": c.get("negocio", "el negocio"),
        "RUBRO": c.get("rubro", ""),
        "PAIS": c.get("pais", ""),
        "MONEDA": c.get("moneda", ""),
        "DUENO": c.get("dueno", "el dueño"),
        "HORARIO": (lambda h: "no indicado (no hace falta para sus tareas)" if h.lower().startswith(("no aplica", "por confirmar")) else h)(c.get("horario", "horario de oficina")),
        "TRATAMIENTO": "usted" if c.get("tratamiento") == "usted" else "tú",
        "FORMALIDAD": {"cercana": "cercano y cálido", "profesional": "profesional y breve",
                       "formal": "formal", "directa": "directo, sin rodeos"}.get(
                           c.get("formalidad", "profesional"), "profesional y breve"),
        "IMPUESTO": c.get("impuesto", "por confirmar"),
        "LISTA_PRECIOS": c.get("lista_de_precios", "ninguna"),
        "AUTONOMIA": c.get("autonomia", "solo-prepara"),
        "HERRAMIENTAS": herramientas(c),
        "LIMITES": limites,
        "REGLAS_FIJAS": bloque_reglas(),
        "TAREA_A_MEDIDA": tarea_medida,
        "TITULO_A_MEDIDA": nombre_medida.replace("-", " ").capitalize() if nombre_medida != "ninguno" else "Tarea a medida",
        "DESCRIPCION_A_MEDIDA": f"Agente a medida para: {tarea_medida.rstrip('. ')}. Úsalo cuando el dueño pida eso o algo parecido.",
        "NUNCA_A_MEDIDA": "- Lo que pueda enviar, pagar, borrar o afectar a terceros sin permiso del dueño.",
        "ENTREGA_A_MEDIDA": "Resumen corto + archivo si corresponde, diciendo qué quedó por confirmar.",
    }

    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    generados, faltantes = [], []
    for ag in agentes:
        src = PLANTILLAS / f"{ag}.md"
        if not src.exists():
            faltantes.append(ag); continue
        contenido = src.read_text(encoding="utf-8")
        for k, v in valores.items():
            contenido = contenido.replace("{{" + k + "}}", v)
        pendientes = re.findall(r"\{\{([A-Z_]+)\}\}", contenido)
        nombre_archivo = ag
        if ag == "a-medida" and nombre_medida != "ninguno":
            nombre_archivo = nombre_medida
            contenido = contenido.replace("name: a-medida", f"name: {nombre_medida}", 1)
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
