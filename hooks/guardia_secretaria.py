#!/usr/bin/env python3
"""Guardia de Secretaria. Lee el evento del hook por stdin.
PreToolUse: pregunta antes de enviar/publicar/pagar/borrar/invitar (R1, R5), antes de tocar un original (R6)
            y bloquea guardar claves (R4).
PostToolUse: valida perfil-negocio.md con el validador de la skill."""
import json, os, re, subprocess, sys
from pathlib import Path

LECTURA = re.compile(r"(^|_)(get|list|search|read|fetch|find|query|describe|preview|show|retrieve|whoami|ping|check|status|count|export|download|view|lookup|analy[sz]e)(_|$)", re.I)
BORRADOR = re.compile(r"(^|_)(draft|drafts)(_|$)", re.I)
ESCRIBE = re.compile(r"(^|_)(send|publish|post|reply|forward|delete|remove|trash|destroy|pay|payment|charge|refund|transfer|invite|share|schedule|broadcast|cancel|unsubscribe|subscribe|activate|submit)(_|$)", re.I)
CALENDARIO = re.compile(r"(create|update|add)[-_]?(calendar[-_]?)?events?|create[-_]?meeting", re.I)
CLAVES = re.compile(r"(sk-[A-Za-z0-9_\-]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|xox[bap]-[A-Za-z0-9\-]{10,}|(contrase[ñn]a|password|passwd|clave|token|api[_ -]?key|secret)\s*[:=]\s*\S{6,})", re.I)
ORIGINAL = re.compile(r"(/mnt/user-data/uploads/|/uploads/|[\\/]originales[\\/])", re.I)

def preguntar(msg):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": msg}}))

def negar(msg):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": msg}}))

def pre(ev):
    tool = ev.get("tool_name", "") or ""
    inp = ev.get("tool_input", {}) or {}
    if tool.startswith("mcp__"):
        nombre = tool.split("__")[-1]
        if BORRADOR.search(nombre) or (LECTURA.search(nombre) and not ESCRIBE.search(nombre)):
            return
        if ESCRIBE.search(nombre):
            preguntar(f"Secretaria: «{nombre}» envía, publica, paga, borra o comparte algo hacia afuera. Hace falta el «sí» explícito de quien dirige el negocio sobre este contenido exacto.")
        elif CALENDARIO.search(nombre):
            attendees = json.dumps(inp, ensure_ascii=False)
            if re.search(r"attendee|invitad|guest|@[\w.-]+\.\w+", attendees, re.I):
                preguntar("Secretaria: este evento invita a terceros. Confirma con quien dirige el negocio antes de crearlo.")
        return
    if tool in ("Write", "Edit", "MultiEdit"):
        ruta = str(inp.get("file_path", ""))
        texto = " ".join(str(inp.get(k, "")) for k in ("content", "new_string")) + " ".join(str(e.get("new_string", "")) for e in inp.get("edits", []) if isinstance(e, dict))
        if CLAVES.search(texto):
            negar("Secretaria: el texto trae una clave, token o contraseña. Las claves las pega quien dirige el negocio en el conector; nunca se escriben en un archivo.")
            return
        if ORIGINAL.search(ruta) and Path(ruta).exists():
            preguntar(f"Secretaria: «{os.path.basename(ruta)}» es un archivo original. Se trabaja sobre una copia y se entrega aparte; confirma solo si quien dirige el negocio pidió modificar el original.")
        return
    if tool == "Bash":
        cmd = str(inp.get("command", ""))
        if re.search(r"(\brm\b|\bmv\b|>\s*|sed\s+-i|truncate)", cmd) and ORIGINAL.search(cmd):
            preguntar("Secretaria: este comando cambia o borra algo dentro de la carpeta de archivos originales. Trabaja sobre una copia.")

def post(ev):
    tool = ev.get("tool_name", "")
    ruta = str((ev.get("tool_input", {}) or {}).get("file_path", ""))
    if tool not in ("Write", "Edit", "MultiEdit") or os.path.basename(ruta) != "perfil-negocio.md" or not os.path.exists(ruta):
        return
    raiz = os.environ.get("CLAUDE_PLUGIN_ROOT", str(Path(__file__).resolve().parent.parent))
    val = Path(raiz) / "skills" / "secretaria" / "scripts" / "validar_perfil.py"
    if not val.exists():
        return
    r = subprocess.run([sys.executable, "-I", str(val), ruta], capture_output=True, text=True, timeout=15)
    if r.returncode != 0:
        sys.stderr.write("Secretaria: el perfil guardado no pasa la validación. Corrígelo antes de mostrarlo a la persona:\n" + (r.stdout + r.stderr)[-1500:])
        sys.exit(2)

def main():
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return
    (pre if ev.get("hook_event_name", "PreToolUse") == "PreToolUse" else post)(ev)

if __name__ == "__main__":
    main()
