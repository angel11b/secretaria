#!/usr/bin/env bash
# Elige el Python disponible y corre el hook del plugin. Si no hay Python, no interviene (sale 0) y avisa.
AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
for PY in python3 python py; do
  if command -v "$PY" >/dev/null 2>&1 && "$PY" -c "import sys; sys.exit(0 if sys.version_info[0]==3 else 1)" >/dev/null 2>&1; then
    exec "$PY" -I "$AQUI/guardia_secretaria.py"
  fi
done
echo "Secretaria: no se encontró Python 3; el hook de seguridad no corrió. No envíes, pagues ni borres nada sin el «sí» explícito de quien dirige el negocio." >&2
exit 0
