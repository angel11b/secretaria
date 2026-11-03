# Entrevista

Se hace con `AskUserQuestion` (si no existe, en texto plano), **una pregunta a la vez**, con opciones concretas. El dueño siempre puede escribir su propia respuesta. Antes de preguntar, mira qué ya se sabe (web del negocio, archivos que subió, perfil anterior): no se pregunta lo que ya está contestado.

La primera pregunta es la que manda: **para qué quiere a la secretaria**. Todo lo demás se adapta a lo que marque. Lo que no marcó no se menciona, no se configura y no se le pide conectar.

## Pregunta 1 · ¿Para qué quieres a tu secretaria?

Muestra el menú completo (puede elegir varias). `AskUserQuestion` admite 4 opciones por pregunta, así que preséntalo en **cuatro preguntas seguidas por grupo**, con `multiSelect: true`, y al final la opción abierta. Si el dueño prefiere escribirlo de corrido, acepta el texto y mapea tú las opciones.

| # | Texto para mostrar (tal cual) | Agente que activa |
|---|---|---|
| **Comunicación** | | |
| 1 | **WhatsApp del negocio** — preparo tus mensajes; si conectas tu WhatsApp de empresa, también los envío con tu permiso | `whatsapp` |
| 2 | **Correo** — ordeno tu bandeja, dejo borradores de respuesta y te digo quién no ha contestado | `redactor` |
| 3 | **Mensajes a clientes** — redacto cotizaciones, recordatorios de pago y confirmaciones con tu tono | `redactor` |
| **Números** | | |
| 4 | **Calculadora de presupuestos / cotizaciones** — partidas, impuesto, margen y versión lista para el cliente | `presupuestos` |
| 5 | **Organizar y revisar Excel** — limpio tablas, detecto errores, duplicados y totales que no cuadran | `analista-excel` |
| 6 | **Control de gastos e ingresos** — qué entró, qué salió, qué falta cobrar, resumen del mes | `finanzas` |
| 7 | **Inventario básico** — stock, qué se está acabando, cuándo reponer | `inventario` |
| **Tiempo y orden** | | |
| 8 | **Agenda y recordatorios** — citas, reuniones, vencimientos; detecto choques de horario | `agenda` |
| 9 | **Pendientes del día / semana** — convierto notas sueltas en lista con prioridad y fecha | `organizador` |
| 10 | **Seguimiento de clientes** — quién pidió qué, en qué estado va, a quién escribirle hoy | `seguimiento-clientes` |
| **Investigación y documentos** | | |
| 11 | **Buscar información** — proveedores, precios, competencia, con fuentes y fecha | `investigador` |
| 12 | **Documentos** — actas, resúmenes, propuestas, contratos simples | `redactor` |
| **Abierta** | | |
| 13 | **Otra cosa: cuéntame** — me describes lo que necesitas y creo un ayudante a medida | `a-medida` |

Muestra los rótulos tal cual: prometen solo lo que la secretaria puede cumplir (por ejemplo, no digas «veo tus mensajes de WhatsApp»; leerlos solo es posible con un receptor, ver `whatsapp.md`).

Cómo agrupar las cuatro preguntas, (máximo 4 opciones por pregunta, que es el tope de `AskUserQuestion`; el dueño siempre puede escribir «ninguna» como respuesta libre, así que no hace falta una casilla para eso): (a) Comunicación 1–3, (b) Números 4–7, (c) Tiempo y orden 8–10, (d) Investigación y documentos 11–12 + «Otra cosa: cuéntame». Si marca «Otra cosa», pide que lo describa en una frase y un ejemplo real.

Después de la pregunta 1, confirma en una línea: «Entonces tu secretaria se encargará de: …». Si marcó más de una, pregunta **cuál es la más urgente** (una pregunta con solo las opciones que marcó): esa es `tarea_1` y con ella se hace la prueba final; si el caso real toca dos (un Excel y una cotización), se prueban las dos. Si marcó más de cinco, pregunta una por una la 1.ª, la 2.ª y la 3.ª (cada una de elección única, sin casillas). Presenta siempre las opciones como viñetas, nunca separadas por barras, y no mezcles dos preguntas en un turno. El orden en que se marca un menú no es prioridad.

## Pregunta 2 · El negocio

**Regla dura: una pregunta por mensaje y un solo dato por pregunta.** Si necesitas dos datos, son dos mensajes; si el dueño no respondió, el turno termina ahí. Una frase de confirmación antes de la siguiente pregunta está bien; una segunda pregunta no.

Orden, cada punto en su propio mensaje:
- **Tu nombre** (después del menú, no antes). Si ya salió en su mensaje, no lo preguntes.
- **¿Cómo se llama tu negocio?**
- **¿A qué se dedica?** (en una frase)
- **Web o redes**, solo si no las dio; si las da, léelas y confirma lo entendido en una línea.
- **¿Cuántas personas lo usarán?** solo yo / yo y un equipo pequeño / equipo mediano o grande.
- **País**, solo si no se dedujo de la web, de un archivo o de la ciudad que ya dio. Nunca «país y ciudad» juntos: la ciudad no se pregunta (si la dice, se anota).
- **Moneda**, solo si no se dedujo.

## Pregunta 3 · Un caso real

«Cuéntame un caso de la última semana donde habrías querido una secretaria para [la opción #1 que marcó]». Se guarda como `caso_de_prueba` y se usa en la prueba final.

## Pregunta 4 · Herramientas (solo las que correspondan)

Pregunta únicamente por las herramientas que necesitan las opciones marcadas:

| Si marcó… | Pregunta |
|---|---|
| 1 WhatsApp | ¿Tu WhatsApp es el de empresa con conexión especial (para negocios con sistema propio) o la app normal de tu teléfono? Con la API se conecta; con la app normal la secretaria prepara los mensajes y tú los envías. |
| 2 Correo | Gmail / Outlook / otro |
| 3 Mensajes a clientes | **Si ya marcó 1, no se repite la pregunta de WhatsApp**: el canal es el mismo y se anota. Si no marcó 1: ¿Por dónde se los mandas? WhatsApp app normal / WhatsApp de empresa con conexión especial / correo / otro. Con app normal o sin conector, te dejo el texto para copiar. |
| 4 Presupuestos | **Obligatorias aunque la ficha o el dueño no las adelante**; si no responde, la clave queda «por confirmar» y se dice una vez. Tres mensajes: «¿Tus precios ya incluyen el impuesto (IGV, IVA…) o se agrega aparte?» (la tasa solo se anota si la dice); «¿Tienes una lista de precios en algún archivo?»; y «¿Cómo calculas tu precio?» con opciones «un porcentaje sobre lo que me cuesta (costo + 30 %)» / «un porcentaje del precio de venta» / «tengo precios fijos por servicio o producto» / «otro: cuéntame». Con precios fijos, `ganancia` queda «no aplica: precios fijos» y no es pendiente. Solo si responde con un porcentaje se pregunta además, en otro mensaje, «¿El precio que ves en la hoja es lo que pagas tú o lo que cobras al cliente?». Y en otro mensaje: «¿Tus cotizaciones llevan siempre alguna partida fija, como mano de obra, envío o instalación?» (sí / no); si dice sí, en otro mensaje «¿Cuánto cobras por esa partida?» (si varía por trabajo, queda «por confirmar» desde la entrevista, no después del sí). El nombre del impuesto se dice con el del país que ya conoces (IGV en Perú, IVA en Colombia…), no «IGV, IVA…» genérico. |
| 4, 5, 6, 7 | Excel en el computador / Google Sheets / ambos / todavía no uso hojas |
| 7 Inventario | En su propio mensaje: «Cuando algo baja del mínimo, ¿repongo hasta el mínimo o hasta un tope?» (hasta el mínimo / hasta el doble del mínimo / otro: cuéntame). |
| 8 Agenda | Si el caso real habla de un plazo o vencimiento, en su propio mensaje: «¿A qué expediente o asunto corresponde ese plazo y cómo se cuenta (días corridos o hábiles)?». |
| 8 Agenda (herramienta) | Google Calendar / Outlook / calendario del teléfono / ninguno |
| 9, 10, 12 | **Obligatorias aunque ya haya respondido la de hojas de cálculo**. Una pregunta por cada lista que corresponda a una opción marcada, en mensajes separados: «¿Dónde guardas tus pendientes?» (solo 9), «¿Dónde guardas la lista de tus clientes?» (solo 10), «¿Dónde guardas tus documentos?» (solo 12). Opciones: Excel o Google Sheets / Notion / Drive / carpetas en el computador / papel o WhatsApp / otro |
| 11 Buscar | nada que preguntar (usa búsqueda web) |

Con esto se construye el inventario Conectado / Falta (ver `conectores.md`). Los archivos locales no necesitan conector: dilo.

## Pregunta 5 · Cómo quiere que sea

- **Horario de trabajo** (con tres opciones que tú construyes según el rubro que ya conoces, más «Otro: cuéntame»; nunca las mismas para todos) (si marcó 1, 3, 8 o 10; en su propio mensaje, sin la hora de recordatorios ni otras preguntas). Si no lo sabe: «por confirmar». La zona horaria **no se pregunta**: se toma del país o ciudad que ya dio (Lima → hora de Lima) y se anota junto al horario.
- **Para la opción 1, 2, 3, 10 o 12 (todo lo que implique escribir a terceros), en su propio mensaje, aunque haya dicho que no escribe a clientes** (la lista de «a quién escribir hoy» igual lleva su nombre): «¿A tus clientes les hablo de tú o de usted?» (de usted por defecto si no responde). Y otro: «¿Quién firma los mensajes?» (tu nombre / el nombre del negocio / otro). Así no aparecen como pendientes después de la prueba.
- **Tono** (un mensaje): cercana y cálida / profesional y breve / formal / directa.
- **Trato** (otro mensaje): de tú / de usted (por defecto, de tú).
- **¿Cuánto puede hacer sola?** tres opciones (si por las herramientas solo queda una, no se pregunta: se dice «como usas la app normal, yo preparo y tú envías» y se anota `solo-prepara`):
  - **Solo prepara** (recomendado): redacta, ordena y propone; tú apruebas lo que sale hacia afuera.
  - **Prepara y agenda cosas internas**: además crea recordatorios y eventos solo para ti (solo se ofrece si hay un calendario conectado o por conectar; con calendario del teléfono o agenda de papel no se ofrece, porque la secretaria no puede escribir ahí).
  - **Prepara y envía lo de rutina**: envía solo mensajes modelo que tú aprobaste antes (solo con WhatsApp de empresa con conexión especial; con la app normal esta opción no existe). Nunca pagos, nunca borrar.
- **Nombre para la secretaria:** 3 sugerencias neutras + escribir otro.

## Pregunta 6 · Límites

«¿Hay algo que nunca debe hacer?» (clientes a los que no se escribe, carpetas privadas, temas delicados). Va a «Límites», con sus palabras pero en tercera persona («los escritos los firma él», «ella escribe a sus clientes»), para que no se lea como si lo dijera la secretaria. Si no responde una pregunta que no cambia ningún entregable, déjala fuera del perfil en vez de arrastrarla como «por confirmar».

## Versión comprimida (3 preguntas)

Solo si el dueño tiene poco tiempo. Nunca menos de tres: (1) para qué la quiere y cuál es lo más urgente, (2) su nombre, el nombre del negocio y a qué se dedica, (3) herramientas que usa. Lo demás toma el valor por defecto (**tamaño: solo yo**, tono profesional, de tú, solo prepara, nombre sugerido, caso de prueba: el archivo que suba) y **cada uno se nombra** al mostrar el perfil para que lo corrija. Nada que no se preguntó se rellena sin decirlo.

## Cómo conducir la entrevista

- Confirma con una línea lo que entendiste después de cada bloque, no después de cada pregunta.
- Si una respuesta es vaga («organizar todo»), pide un ejemplo concreto.
- No expliques la tecnología (MCP, agentes). Di «conectar tu WhatsApp», «dejar lista a la que revisa tu Excel».
- Si el dueño no sabe una respuesta, escribe «por confirmar» en el perfil. No la inventes (regla R2).
- Si menciona una herramienta de una opción que no marcó («uso Gmail» sin marcar Correo), no la configures, no la pongas en «Herramientas» y no la menciones en ningún lado (ni en Límites, ni en la tabla, ni en los ayudantes). Si en cambio la **excluye con palabras** («no toques mi correo»), eso es un límite y una fila «No se usará» en la tabla; una sola línea por herramienta.
- El horario se pregunta si marcó 1, 3, 8 o 10; si no, queda «no aplica» sin preguntarlo y no se le menciona.
- Cada herramienta de la tabla de herramientas se pregunta aunque la ficha o el dueño no la haya adelantado: si no responde, la fila va «por confirmar» y se dice una vez.
