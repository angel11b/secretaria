# Plantilla de `perfil-negocio.md`

El perfil es el único lugar donde queda lo que la secretaria sabe del negocio. Todos los agentes lo leen antes de trabajar. Los scripts leen las líneas con formato `- clave: valor`, así que respeta ese formato y los nombres de las claves.

Se muestra completo al dueño y solo se guarda con su aprobación explícita.

Dónde se guarda: `secretaria-config/perfil-negocio.md` en la carpeta de trabajo del dueño. Si hay memoria persistente disponible, deja además un resumen de 5 líneas allí para que sobreviva entre sesiones.

Valores permitidos:
- `autonomia`: `solo-prepara` | `prepara-y-agenda-interno` | `prepara-y-envia-rutina`
- `formalidad`: `cercana` | `profesional` | `formal` | `directa`
- `tratamiento`: `tu` | `usted`
- `agentes`: lista separada por comas de `whatsapp`, `redactor`, `presupuestos`, `analista-excel`, `finanzas`, `inventario`, `agenda`, `organizador`, `seguimiento-clientes`, `investigador`, `a-medida`
- `opciones_elegidas`: números del menú de la pregunta 1 separados por comas (por ejemplo `1, 4, 5`); cada opción debe tener su agente en `agentes` y viceversa (el validador lo comprueba)
- `tarea_a_medida`: texto libre, solo si eligió «Otra cosa»; si no, `ninguna`
- `nombre_a_medida`: nombre corto en kebab-case del ayudante a medida (por ejemplo `control-semestral-pacientes`); si no hay, `ninguno`
- `horario`: se pregunta si eligió 1, 3, 8 o 10 (puede quedar «por confirmar»); si no, escribe `no aplica` sin preguntarlo (no es un dato pendiente: no hace falta)
- Estados de la tabla de conectores: `Conectado` (hay conector y se probó) | `Conectado (otra cuenta)` (la herramienta es de otra persona; falta conectar la del dueño) | `Con archivos` (sin conector, el dueño sube o pega el archivo) | `Falta` (hay que conectar; se dice cómo) | `No se usará` (solo lo que el dueño excluyó con palabras). Las categorías que no marcó no van en la tabla.

---

````markdown
# Perfil del negocio

> Creado el {{FECHA}} · Revisado por {{la dueña | el dueño | quien dirige el negocio}}: {{pendiente | sí (fecha)}}

## Negocio
- negocio: {{nombre del negocio}}
- rubro: {{a qué se dedica, en una línea}}
- tamano: {{solo yo | equipo pequeño | equipo mediano o grande}}
- pais: {{país}}
- moneda: {{moneda y símbolo}}
- impuesto: {{nombre y si los precios lo incluyen, con la tasa solo si el dueño la dijo: "IGV, precios con IGV incluido" | "IGV 18 %, se agrega aparte" | "IVA 19 %, se agrega aparte" | por confirmar | "no aplica" si no eligió presupuestos (4) ni gastos (6)}}
- ganancia: {{"costo + 30 %" | "30 % del precio de venta" | "no aplica: precios fijos" | por confirmar | "no aplica" si no eligió presupuestos (4)}}
- criterio_de_reposicion: {{"hasta el mínimo" | "hasta el doble del mínimo" | otro | "no aplica" si no eligió inventario (7)}}
- partida_fija: {{"mano de obra: S/ …" | "ninguna" | por confirmar | "no aplica" si no eligió presupuestos (4)}}
- lista_de_precios: {{archivo u hoja con los precios | "ninguna, los precios los da quien dirige el negocio" | "precios fijos por servicio: …" | "no aplica" si no eligió presupuestos (4)}}
- idioma: {{español | otro}}
- web_o_redes: {{enlaces o "ninguna"}}

## Quien dirige el negocio
- dueno: {{nombre}}
- genero: {{mujer | hombre | no se sabe}} (se deduce de cómo habla de sí: «soy contadora» → mujer; o de un nombre que no deja duda: Walter, Pepe → hombre; Karla, Patricia, Rocío → mujer. No se pregunta. «No se sabe» solo si el nombre es ambiguo)
- horario: {{días y horas, zona horaria}}

## Para qué la quiere (pregunta 1)
- opciones_elegidas: {{1, 4, 5}}
- tarea_1: {{la más urgente, con el nombre de la opción}}
- tarea_2: {{...}}
- tarea_3: {{...}}
- tarea_a_medida: {{texto de "Otra cosa" | ninguna}}
- nombre_a_medida: {{kebab-case | ninguno}}
- caso_de_prueba: {{el caso real contado en la entrevista}}

## Herramientas (solo las que corresponden a las opciones elegidas)
- whatsapp: {{WhatsApp de empresa con conexión especial | app normal | no aplica}}
- hojas_de_calculo: {{Excel | Google Sheets | ambos | ninguna | no aplica}}
- correo: {{Gmail | Outlook | otro | no tocar | no aplica}}
- calendario: {{Google Calendar | Outlook | otro | ninguno | no aplica}}
- pendientes_y_documentos: {{Excel | Google Sheets | Notion | Drive | carpetas | papel o WhatsApp | otro | no aplica}}

## Clientes (solo si eligió 1, 3 o 10)
- trato_con_clientes: {{tu | usted | no aplica}}
- firma_mensajes: {{nombre con el que se firman los mensajes | no aplica}}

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
| {{categoría de una opción marcada}} | {{Conectado / Con archivos / Falta / No se usará}} | {{qué herramienta, o qué falta y cómo conectarla}} |

## Límites de quien dirige el negocio
- {{cosas que nunca debe hacer, o "ninguno por ahora"}}

## Reglas fijas
{{COPIAR AQUÍ EL BLOQUE EXACTO de reference/reglas-fijas.md, desde la primera hasta la última regla R, sin cambios}}

---
Secretaria configurada con la herramienta de Angel · Adsmastery
````

## Notas

- Lo que ve el dueño es la versión legible (SKILL.md paso 4.4); las claves `agentes`, `autonomia`, `tratamiento`, `formalidad`, `opciones_elegidas`, `nombre_a_medida` son para los scripts y no se le leen tal cual.
- Una misma herramienta va en una sola clave: si la hoja de clientes es la misma que la de pendientes, ponla en una y en la otra escribe «la misma hoja».
- `caso_de_prueba` se usa en la fase de prueba (paso 5 de `SKILL.md`). Si el dueño no contó uno, pídelo antes de dar el perfil por cerrado.
- Si algo no se sabe, escribe `por confirmar`. Los campos vacíos o con `{{...}}` sin reemplazar hacen fallar `validar_perfil.py`.
- La fila de la tabla se repite por categoría (hojas de cálculo, correo, calendario, documentos, tareas, investigación).


## Reglas de llenado adicionales
- `rubro`: copia solo la frase del dueño; no añadas servicios que salieron del caso.
- «Límites»: transcribe sus frases con sus palabras, pasadas a tercera persona («los escritos los firma él»). Los ayudantes copian esa frase tal cual; no la amplían ni la reformulan.
- `pendientes_y_documentos`: no lo rellenes si no marcó 9 o 12. La lista de socios o clientes va en `hojas_de_calculo`.
- Si `genero` es mujer, escribe «Revisado por la dueña» y los ayudantes dirán «la dueña»; si no se sabe, «Revisado por quien dirige el negocio». Las claves (`dueno`, `genero`) no cambian; los títulos de sección ya no dicen «dueño».
