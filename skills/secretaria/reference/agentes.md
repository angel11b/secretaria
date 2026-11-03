# Agentes de la secretaria

Los agentes son especialistas con instrucciones propias. La secretaria (la que habla con el dueño) decide a cuál pasar cada tarea. Solo se activan los que el dueño marcó en la pregunta 1 de la entrevista: menos agentes, menos confusión.

Las plantillas están en `assets/agentes/`. El script `scripts/generar_agentes.py` las rellena con el perfil aprobado y las deja listas en la carpeta de agentes del dueño (`.claude/agents/` en Claude Code o Cowork). En el chat de claude.ai los archivos de agente no se cargan: ahí la secretaria sigue las mismas instrucciones leyendo la plantilla directamente.

## Catálogo

| Agente | Opción del menú | Qué hace | Qué nunca hace |
|---|---|---|---|
| `whatsapp` | 1 | Inventario de números, plantillas y calidad; redacta y crea plantillas; envía solo plantillas aprobadas con «sí» explícito; lee mensajes del receptor si existe | Enviar sin confirmación; escribir a números que no dio el dueño; inventar plantillas aprobadas |
| `redactor` | 2, 3, 12 | Borradores de correos, mensajes a clientes, actas, propuestas y contratos simples, con el tono del perfil | Enviar; firmar; dar por cerrado un contrato sin revisión del dueño |
| `presupuestos` | 4 | Presupuestos y cotizaciones con partidas, impuestos, margen y condiciones; recalcula totales y marca lo que falta | Inventar precios; enviarlo al cliente |
| `analista-excel` | 5 | Revisa tablas: fórmulas rotas, duplicados, vacíos, totales que no cuadran, formatos mezclados; entrega informe + copia corregida | Sobrescribir el original; borrar filas sin avisar |
| `finanzas` | 6 | Registro mensual de ingresos y gastos, cobros pendientes, resumen simple del mes | Mover dinero; clasificar como «cobrado» sin comprobante |
| `inventario` | 7 | Stock actual, productos por agotarse, sugerencia de reposición con fecha | Hacer pedidos; cambiar precios |
| `agenda` | 8 | Ordena la semana, detecta choques, propone horarios, redacta recordatorios | Invitar a terceros o aceptar reuniones sin permiso |
| `organizador` | 9 | Convierte notas sueltas en lista priorizada con responsable y fecha | Marcar tareas como hechas sin evidencia |
| `seguimiento-clientes` | 10 | Mini CRM: quién pidió qué, estado, próximo paso y a quién escribir hoy | Contactar clientes por su cuenta; borrar registros |
| `investigador` | 11 | Busca en la web y entrega resumen con fuente y fecha de cada dato | Presentar como hecho lo que no pudo confirmar |
| `a-medida` | 13 (Otra cosa) | Plantilla en blanco que se rellena con lo que el dueño describió | Lo mismo que todos: reglas fijas intactas |

Si el dueño marcó 2, 3 y 12, se genera **un solo** `redactor` con las tres tareas en su descripción.

## Cómo se genera cada agente

Cada plantilla trae marcadores `{{...}}` que el script reemplaza con el perfil:

- `{{NOMBRE_SECRETARIA}}`, `{{NEGOCIO}}`, `{{RUBRO}}`, `{{PAIS}}`, `{{MONEDA}}`, `{{DUENO}}`, `{{HORARIO}}`
- `{{TRATAMIENTO}}`, `{{FORMALIDAD}}`, `{{AUTONOMIA}}`
- `{{HERRAMIENTAS}}` (lo que el dueño usa), `{{LIMITES}}` (sección del perfil)
- `{{TAREA_A_MEDIDA}}` (solo en `a-medida`: lo que el dueño escribió en «Otra cosa»)
- `{{REGLAS_FIJAS}}` (el bloque exacto de `reglas-fijas.md`)

Los agentes nacen con herramientas mínimas (leer, escribir archivos, buscar). Ninguno trae herramientas para enviar correos ni mensajes: el envío, cuando el dueño lo permite, lo hace la secretaria principal con la plantilla aprobada y la puerta de confirmación del conector.

## Agente a medida («Otra cosa: cuéntame»)

1. Pide al dueño una frase de qué necesita y un ejemplo real de la última semana.
2. Escribe en el perfil `tarea_a_medida:` (la frase) y `nombre_a_medida:` (kebab-case, por ejemplo `control-semestral-pacientes`). El script nombra el archivo `secretaria-<nombre_a_medida>.md` y pone ese nombre en `name:`, así dos ayudantes a medida no se pisan.
3. Tras generar, edita el archivo: descripción de cuándo se activa, «Qué hace» en 3–5 líneas y «Qué nunca hace» en 2–3 líneas (piensa qué daño causaría equivocarse). Borra el texto guía entre paréntesis; el script avisa si queda.
4. Herramientas: nace con las mínimas (leer, escribir, buscar en archivos). Si la tarea necesita cálculo (`Bash`) o buscar en la web, agrégalo y dilo al dueño al mostrárselo; con datos delicados (salud, finanzas) no agregues web.
5. Muestra el ayudante al dueño antes de usarlo. Ajusta con lo que diga.

Si lo que pide ya lo cubre un agente del catálogo (por ejemplo «cotizaciones» es `presupuestos`), usa ese y dilo.

## Cuándo no usar un agente

Si la tarea es de un solo paso («¿qué día cae el 15?», «cámbiame este párrafo»), responde la secretaria directamente. Los agentes valen la pena para trabajos de varios pasos o con archivos grandes.


## Qué modelo usa cada ayudante

Cada archivo de agente lleva su campo `model`; Claude Code y Cowork lo respetan (en el chat de claude.ai todo corre con el modelo de la sesión).

| Modelo | Ayudantes | Por qué |
|---|---|---|
| `haiku` | organizador, agenda, seguimiento-clientes, inventario, investigador | Leen listas y hojas, ordenan y clasifican: mucho volumen, poco juicio. Ahorra tokens. |
| `sonnet` | analista-excel, finanzas, presupuestos, redactor, whatsapp, whatsapp-app, a-medida | Cálculos, fórmulas y textos que salen a clientes: un fallo cuesta dinero. |

El dueño puede cambiarlo editando la línea `model:` del archivo. Las reglas fijas y los límites van en todos, así que el modelo no cambia la seguridad.

## Qué no va dentro de un ayudante

- Notas de la sesión («la herramienta mostraba el negocio de otra persona», «hoy no hay calendario»): eso vive en la tabla del perfil. Dentro del ayudante va solo la regla estable: «Usa solo la cuenta del dueño; si una herramienta muestra otra cuenta, no uses sus datos».
- Herramientas que ese ayudante no usa (el de inventario no necesita WhatsApp).
- Funciones que el dueño no marcó (correo, documentos, borradores a clientes, resumen semanal): el generador las quita; no las vuelvas a escribir a mano.

## Personalización obligatoria

El generador escribe al inicio de «Qué haces» viñetas propias del negocio (caso real, impuesto, cómo calcula el precio, criterio de reposición, trato y firma, horario) tomadas del perfil. Léelas: si el caso real menciona algo que el ayudante necesita y no aparece (un proveedor, un producto, una regla del rubro), agrega una viñeta más con las palabras del dueño; no reescribas las que vienen. Un ayudante sin ninguna viñeta del negocio no está listo. Al presentar un ayudante a medida al dueño usa cuatro líneas: para qué sirve, qué te entrego, qué nunca hace, qué necesito de ti.
