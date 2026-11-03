# Entrevista

Se hace con `AskUserQuestion` (si no existe, en texto plano), **una pregunta a la vez**, con opciones concretas. El dueño siempre puede escribir su propia respuesta. Antes de preguntar, mira qué ya se sabe (web del negocio, archivos que subió, perfil anterior): no se pregunta lo que ya está contestado.

La primera pregunta es la que manda: **para qué quiere a la secretaria**. Todo lo demás se adapta a lo que marque. Lo que no marcó no se menciona, no se configura y no se le pide conectar.

## Pregunta 1 · ¿Para qué quieres a tu secretaria?

Muestra el menú completo (puede elegir varias). `AskUserQuestion` admite 4 opciones por pregunta, así que preséntalo en **cuatro preguntas seguidas por grupo**, con `multiSelect: true`, y al final la opción abierta. Si el dueño prefiere escribirlo de corrido, acepta el texto y mapea tú las opciones.

| # | Texto para mostrar (tal cual) | Agente que activa |
|---|---|---|
| **Comunicación** | | |
| 1 | **WhatsApp del negocio** — preparo tus mensajes y plantillas; si conectas tu WhatsApp de empresa, también los envío con tu permiso | `whatsapp` |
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

Cómo agrupar las cuatro preguntas, **todas con la opción «Ninguna de estas» al final**: (a) Comunicación 1–3, (b) Números 4–7, (c) Tiempo y orden 8–10, (d) Investigación y documentos 11–12 + «Otra cosa: cuéntame». Si marca «Otra cosa», pide que lo describa en una frase y un ejemplo real.

Después de la pregunta 1, confirma en una línea: «Entonces tu secretaria se encargará de: …». Si marcó más de una, pregunta **cuál es la más urgente** (una pregunta con solo las opciones que marcó): esa es `tarea_1` y con ella se hace la prueba final; si el caso real toca dos (un Excel y una cotización), se prueban las dos. Si marcó más de cinco, pide que ordene las tres primeras. El orden en que se marca un menú no es prioridad.

## Pregunta 2 · El negocio

- **¿Cómo te llamas y cómo se llama tu negocio? ¿A qué se dedica?** (una pregunta, tres datos). Si da web o redes, léelas y confirma lo entendido en una línea.
- **¿Cuántas personas lo usarán?** solo yo / yo y un equipo pequeño / equipo mediano o grande.
- **País y moneda.** Solo si no se dedujo de la web o de un archivo.

## Pregunta 3 · Un caso real

«Cuéntame un caso de la última semana donde habrías querido una secretaria para [la opción #1 que marcó]». Se guarda como `caso_de_prueba` y se usa en la prueba final.

## Pregunta 4 · Herramientas (solo las que correspondan)

Pregunta únicamente por las herramientas que necesitan las opciones marcadas:

| Si marcó… | Pregunta |
|---|---|
| 1 WhatsApp | ¿Usas WhatsApp de empresa conectado a Meta (API) o la app normal de WhatsApp Business del teléfono? Con la API se conecta; con la app normal la secretaria prepara los mensajes y tú los envías. |
| 2 Correo | Gmail / Outlook / otro |
| 3 Mensajes a clientes | ¿Por dónde se los mandas? WhatsApp app normal / WhatsApp API / correo / otro. Con app normal o sin conector, te dejo el texto para copiar. |
| 4 Presupuestos | ¿Tus precios ya incluyen el impuesto (IGV, IVA…) o se agrega aparte? ¿Tienes una lista de precios en algún archivo? Si no sabes, queda «por confirmar» y la primera cotización te lo pregunta con las dos versiones. |
| 4, 5, 6, 7 | Excel en el computador / Google Sheets / ambos / todavía no uso hojas |
| 8 Agenda | Google Calendar / Outlook / calendario del teléfono / ninguno |
| 9, 10, 12 | ¿Dónde guardas la lista (de clientes, pendientes o documentos)? Excel o Google Sheets / Notion / Drive / carpetas en el computador / papel o WhatsApp / otro |
| 11 Buscar | nada que preguntar (usa búsqueda web) |

Con esto se construye el inventario Conectado / Falta (ver `conectores.md`). Los archivos locales no necesitan conector: dilo.

## Pregunta 5 · Cómo quiere que sea

- **Horario de trabajo y zona horaria** (solo si marcó 8 o 10).
- **Tono:** cercana y cálida / profesional y breve / formal / directa.
- **Trato:** de tú / de usted (por defecto, de tú).
- **¿Cuánto puede hacer sola?** tres opciones:
  - **Solo prepara** (recomendado): redacta, ordena y propone; tú apruebas lo que sale hacia afuera.
  - **Prepara y agenda cosas internas**: además crea recordatorios y eventos solo para ti.
  - **Prepara y envía lo de rutina**: envía solo plantillas que tú aprobaste antes. Nunca pagos, nunca borrar.
- **Nombre para la secretaria:** 3 sugerencias neutras + escribir otro.

## Pregunta 6 · Límites

«¿Hay algo que nunca debe hacer?» (clientes a los que no se escribe, carpetas privadas, temas delicados). Va a «Límites del dueño».

## Versión comprimida (3 preguntas)

Solo si el dueño tiene poco tiempo. Nunca menos de tres: (1) para qué la quiere y cuál es lo más urgente, (2) su nombre, el nombre del negocio y a qué se dedica, (3) herramientas que usa. Lo demás toma el valor por defecto (**tamaño: solo yo**, tono profesional, de tú, solo prepara, nombre sugerido, caso de prueba: el archivo que suba) y **cada uno se nombra** al mostrar el perfil para que lo corrija. Nada que no se preguntó se rellena sin decirlo.

## Cómo conducir la entrevista

- Confirma con una línea lo que entendiste después de cada bloque, no después de cada pregunta.
- Si una respuesta es vaga («organizar todo»), pide un ejemplo concreto.
- No expliques la tecnología (MCP, agentes). Di «conectar tu WhatsApp», «dejar lista a la que revisa tu Excel».
- Si el dueño no sabe una respuesta, escribe «por confirmar» en el perfil. No la inventes (regla R2).
- Si menciona una herramienta de una opción que no marcó («uso Gmail» sin marcar Correo), no la configures ni la pongas en «Herramientas»: déjala en «Límites del dueño» como «Mencionado, no activado: Gmail». Si en cambio la **excluye con palabras** («no toques mi correo»), eso es un límite y una fila «No se usará» en la tabla; no agregues además «Mencionado, no activado»: una sola línea por herramienta.
- El horario solo se pregunta si marcó 8 (agenda) o 10 (seguimiento); si no, queda «no aplica» sin preguntarlo y no se le menciona.
