#!/usr/bin/env python3
"""Valida un perfil-negocio.md antes de mostrarlo al dueño.

Uso: python validar_perfil.py ruta/perfil-negocio.md

Revisa: claves obligatorias presentes y sin {{...}}, valores permitidos,
agentes del catálogo, reglas fijas copiadas tal cual, sin voseo, sin «armar».
Sale con código 0 si todo está bien, 1 si hay errores.
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REGLAS = AQUI.parent / "reference" / "reglas-fijas.md"

OBLIGATORIAS = [
    "negocio", "rubro", "tamano", "pais", "moneda", "impuesto", "lista_de_precios", "idioma",
    "dueno",
    "opciones_elegidas", "tarea_1", "tarea_a_medida", "nombre_a_medida", "caso_de_prueba",
    "whatsapp", "hojas_de_calculo", "correo", "calendario", "pendientes_y_documentos",
    "nombre_secretaria", "formalidad", "tratamiento", "autonomia", "agentes",
]
PERMITIDOS = {
    "autonomia": {"solo-prepara", "prepara-y-agenda-interno", "prepara-y-envia-rutina"},
    "formalidad": {"cercana", "profesional", "formal", "directa"},
    "tratamiento": {"tu", "usted"},
}
AGENTES = {
    "whatsapp", "redactor", "presupuestos", "analista-excel", "finanzas", "inventario",
    "agenda", "organizador", "seguimiento-clientes", "investigador", "a-medida",
}
OPCION_AGENTE = {
    "1": "whatsapp", "2": "redactor", "3": "redactor", "4": "presupuestos", "5": "analista-excel",
    "6": "finanzas", "7": "inventario", "8": "agenda", "9": "organizador",
    "10": "seguimiento-clientes", "11": "investigador", "12": "redactor", "13": "a-medida",
}
VOSEO = re.compile(r"\b(vos|tenés|querés|podés|sabés|hacé|mirá|fijate|decime)\b", re.I)
ARMAR = re.compile(r"\barm(a|ar|amos|ame|ó|ado|ando)\b", re.I)


def leer_claves(texto):
    claves = {}
    for m in re.finditer(r"^- ([a-z_0-9]+):\s*(.*)$", texto, re.M):
        claves[m.group(1)] = m.group(2).strip()
    return claves


def bloque_reglas(texto):
    m = re.search(r"<!-- INICIO-REGLAS -->\n(.*?)<!-- FIN-REGLAS -->", texto, re.S)
    return m.group(1).strip() if m else None


def main(ruta):
    errores, avisos = [], []
    texto = Path(ruta).read_text(encoding="utf-8")
    claves = leer_claves(texto)

    for k in OBLIGATORIAS:
        if k not in claves:
            errores.append(f"falta la clave «{k}»")
        elif not claves[k] or "{{" in claves[k]:
            errores.append(f"la clave «{k}» está vacía o sin rellenar")

    for k, ok in PERMITIDOS.items():
        v = claves.get(k, "")
        if v and v not in ok:
            errores.append(f"«{k}: {v}» no es válido; usa uno de {sorted(ok)}")

    ag = [a.strip() for a in claves.get("agentes", "").split(",") if a.strip()]
    if not ag:
        errores.append("«agentes» no tiene ningún agente")
    for a in ag:
        if a not in AGENTES:
            errores.append(f"agente desconocido «{a}»; catálogo: {sorted(AGENTES)}")
    if "a-medida" in ag and claves.get("tarea_a_medida", "ninguna").lower() == "ninguna":
        errores.append("hay agente a-medida pero «tarea_a_medida» dice ninguna")
    if "a-medida" in ag and claves.get("nombre_a_medida", "ninguno").lower() == "ninguno":
        errores.append("hay agente a-medida pero falta «nombre_a_medida» (kebab-case)")

    opciones = [o.strip() for o in claves.get("opciones_elegidas", "").split(",") if o.strip()]
    for o in opciones:
        if o not in OPCION_AGENTE:
            errores.append(f"opción «{o}» no existe en el menú (1–13)")
        elif OPCION_AGENTE[o] not in ag:
            errores.append(f"la opción {o} necesita el agente «{OPCION_AGENTE[o]}» en «agentes»")
    for a in ag:
        if a in AGENTES and a not in {OPCION_AGENTE[o] for o in opciones if o in OPCION_AGENTE}:
            errores.append(f"el agente «{a}» no corresponde a ninguna opción elegida")
    if any(o in opciones for o in ("8", "10")) and not claves.get("horario", "").strip():
        errores.append("marcó agenda (8) o seguimiento (10): falta la clave «horario» (puede ser «por confirmar»)")

    if claves.get("whatsapp", "").lower().startswith(("app", "con archivos")) and claves.get("autonomia") == "prepara-y-envia-rutina":
        errores.append("WhatsApp con app normal no puede enviar: «autonomia» debe ser solo-prepara")

    if "{{" in texto:
        errores.append("quedan marcadores {{...}} sin reemplazar")

    esperado = bloque_reglas(REGLAS.read_text(encoding="utf-8")) if REGLAS.exists() else None
    encontrado = None
    m = re.search(r"## Reglas fijas\n(.*?)(?:\n---|\Z)", texto, re.S)
    if m:
        encontrado = "\n".join(l for l in m.group(1).strip().splitlines() if l.startswith("- R"))
    if esperado is None:
        avisos.append("no encontré reference/reglas-fijas.md; no pude comparar las reglas")
    elif not encontrado:
        errores.append("falta la sección «## Reglas fijas» con las reglas R1–R7")
    elif encontrado.strip() != esperado.strip():
        errores.append("las reglas fijas no coinciden con reference/reglas-fijas.md (cópialas tal cual)")

    if "Angel · Adsmastery" not in texto:
        avisos.append("falta la línea de cierre «Secretaria configurada con la herramienta de Angel · Adsmastery»")
    if VOSEO.search(texto):
        avisos.append("hay voseo en el perfil; usa español latino neutro")
    if ARMAR.search(texto):
        avisos.append("aparece el verbo «armar»; usa construye / prepara / planea")
    if any(o in opciones for o in ("1", "2", "3", "10", "12")) and not claves.get("trato_con_clientes"):
        avisos.append("eligió 1, 3 o 10 pero falta «trato_con_clientes» (tu | usted)")
    if any(o in opciones for o in ("1", "2", "3", "10", "12")) and not claves.get("firma_mensajes"):
        avisos.append("eligió 1, 3 o 10 pero falta «firma_mensajes»")
    if claves.get("ganancia", "").lower().startswith("por confirmar"):
        avisos.append("«ganancia» por confirmar: pregunta «¿Cómo calculas tu precio?» (tiene la opción precios fijos); no debe quedar pendiente")
    if "4" in opciones and not claves.get("ganancia"):
        avisos.append("eligió presupuestos (4) pero falta «ganancia» (costo + X % | X % del precio | por confirmar)")
    if "7" in opciones and not claves.get("criterio_de_reposicion"):
        avisos.append("eligió inventario (7) pero falta «criterio_de_reposicion»")
    if claves.get("impuesto", "").lower().startswith("por confirmar") and not any(o in opciones for o in ("4", "6")):
        avisos.append("«impuesto» dice por confirmar pero no eligió 4 ni 6: escribe «no aplica» y no se lo menciones al dueño")
    if claves.get("horario", "").lower().startswith("por confirmar") and not any(o in opciones for o in ("1", "3", "8", "10")):
        avisos.append("«horario» dice por confirmar pero no eligió 1, 3, 8 ni 10: escribe «no aplica» y no se lo menciones al dueño")
    sin_reglas = re.sub(r"## Reglas fijas.*", "", texto, flags=re.S).lower()
    if "por confirmar" in sin_reglas:
        n = sin_reglas.count("por confirmar")
        avisos.append(f"{n} dato(s) «por confirmar»: está bien, pero recuérdaselo al dueño")

    for e in errores:
        print(f"ERROR  {e}")
    for a in avisos:
        print(f"AVISO  {a}")
    if errores:
        print(f"\n{len(errores)} error(es). Corrige y vuelve a validar.")
        return 1
    print("\nPerfil válido ✓")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
