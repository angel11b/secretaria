# Plantilla de `perfil-negocio.md`

El perfil es el único lugar donde queda lo que la secretaria sabe del negocio. Todos los agentes lo leen antes de trabajar. Los scripts leen las líneas con formato `- clave: valor`, así que respeta ese formato y los nombres de las claves.

Se muestra completo al dueño y solo se guarda con su aprobación explícita.

Dónde se guarda: `secretaria-config/perfil-negocio.md` en la carpeta de trabajo del dueño. Si hay memoria persistente disponible, deja además un resumen de 5 líneas allí para que sobreviva entre sesiones.

Valores permitidos:
- `autonomia`: `solo-prepara` | `prepara-y-agenda-interno` | `prepara-y-envia-rutina`
- `formalidad`: `cercana` | `profesional` | `formal` | `directa`
- `tratamiento`: `tu` | `usted`
- `agentes`: lista separada por comas de `whatsapp`, `redactor`, `presupuestos`, `analista-excel`, `finanzas`, `inventario`, `agenda`, `organizador`, `seguimiento-clientes`, `investigador`, `a-medida`
- `opciones_elegidas`: números del menú de la pregunta 1 separados por comas (por ejemplo `1, 4, 5`)
- `tarea_a_medida`: texto libre, solo si eligió «Otra cosa»; si no, `ninguna`

---

````markdown
# Perfil del negocio

> Creado el {{FECHA}} · Revisado por el dueño: sí

## Negocio
- negocio: {{nombre del negocio}}
- rubro: {{a qué se dedica, en una línea}}
- tamano: {{solo yo | equipo pequeño | equipo mediano o grande}}
- pais: {{país}}
- moneda: {{moneda y símbolo}}
- idioma: {{español | otro}}
- web_o_redes: {{enlaces o "ninguna"}}

## Dueño
- dueno: {{nombre}}
- horario: {{días y horas, zona horaria}}

## Para qué la quiere (pregunta 1)
- opciones_elegidas: {{1, 4, 5}}
- tarea_1: {{la más urgente, con el nombre de la opción}}
- tarea_2: {{...}}
- tarea_3: {{...}}
- tarea_a_medida: {{texto de "Otra cosa" | ninguna}}
- caso_de_prueba: {{el caso real contado en la entrevista}}

## Herramientas (solo las que corresponden a las opciones elegidas)
- whatsapp: {{API de WhatsApp Business | app normal | no aplica}}
- hojas_de_calculo: {{Excel | Google Sheets | ambos | ninguna | no aplica}}
- correo: {{Gmail | Outlook | otro | no tocar | no aplica}}
- calendario: {{Google Calendar | Outlook | otro | ninguno | no aplica}}
- pendientes_y_documentos: {{Notion | Drive | carpetas | otro | no aplica}}

## Secretaria
- nombre_secretaria: {{nombre}}
- formalidad: {{cercana | profesional | formal | directa}}
- tratamiento: {{tu | usted}}
- autonomia: {{solo-prepara | prepara-y-agenda-interno | prepara-y-envia-rutina}}

## Agentes activos
- agentes: {{lista}}

## Conectores y herramientas
| Categoría | Estado | Detalle |
|---|---|---|
| {{categoría}} | {{Conectado / Falta / No se usará}} | {{qué herramienta o qué falta}} |

## Límites del dueño
- {{cosas que nunca debe hacer, o "ninguno por ahora"}}

## Reglas fijas
{{COPIAR AQUÍ EL BLOQUE EXACTO de reference/reglas-fijas.md, desde la primera hasta la última regla R, sin cambios}}

---
Secretaria configurada con la herramienta de Angel · Adsmastery
````

## Notas

- `caso_de_prueba` se usa en la fase de prueba (paso 5 de `SKILL.md`). Si el dueño no contó uno, pídelo antes de dar el perfil por cerrado.
- Si algo no se sabe, escribe `por confirmar`. Los campos vacíos o con `{{...}}` sin reemplazar hacen fallar `validar_perfil.py`.
- La fila de la tabla se repite por categoría (hojas de cálculo, correo, calendario, documentos, tareas, investigación).
