# Entrevista

Se hace con `AskUserQuestion` (si no existe, en texto plano), **una pregunta a la vez**, con opciones concretas. El dueño siempre puede escribir su propia respuesta. Antes de preguntar, mira qué ya se sabe (web del negocio, archivos que subió, perfil anterior): no se pregunta lo que ya está contestado.

La primera pregunta es la que manda: **para qué quiere a la secretaria**. Todo lo demás se adapta a lo que marque. Lo que no marcó no se menciona, no se configura y no se le pide conectar.

## Pregunta 1 · ¿Para qué quieres a tu secretaria?

Muestra el menú completo (puede elegir varias). `AskUserQuestion` admite 4 opciones por pregunta, así que preséntalo en **cuatro preguntas seguidas por grupo**, con `multiSelect: true`, y al final la opción abierta. Si el dueño prefiere escribirlo de corrido, acepta el texto y mapea tú las opciones.

| # | Opción | Qué hará la secretaria | Agente que activa |
|---|---|---|---|
| **Comunicación** | | | |
| 1 | WhatsApp del negocio | Ver números y plantillas, crear plantillas, enviar mensajes aprobados; leer mensajes de clientes si se conecta el receptor | `whatsapp` |
| 2 | Correo | Ordenar la bandeja, dejar borradores de respuesta, seguimiento a quien no contesta | `redactor` |
| 3 | Mensajes a clientes | Redactar cotizaciones, recordatorios de pago, confirmaciones en el tono del negocio | `redactor` |
| **Números** | | | |
| 4 | Calculadora de presupuestos / cotizaciones | Partidas, impuestos, margen, versión lista para el cliente | `presupuestos` |
| 5 | Organizar y revisar Excel | Limpiar tablas, detectar errores, duplicados y totales que no cuadran | `analista-excel` |
| 6 | Control de gastos e ingresos | Registro mensual simple: qué se cobró, qué falta cobrar, en qué se gastó | `finanzas` |
| 7 | Inventario básico | Stock, qué se está acabando, cuándo reponer | `inventario` |
| **Tiempo y orden** | | | |
| 8 | Agenda y recordatorios | Citas, reuniones, vencimientos; detecta choques de horario | `agenda` |
| 9 | Pendientes del día / semana | Convierte notas sueltas en lista con prioridad y fecha | `organizador` |
| 10 | Seguimiento de clientes (mini CRM) | Quién pidió qué, en qué estado va, a quién escribirle hoy | `seguimiento-clientes` |
| **Investigación y documentos** | | | |
| 11 | Buscar información | Proveedores, precios, competencia, datos actuales con fuentes | `investigador` |
| 12 | Documentos | Actas, resúmenes, contratos simples, propuestas | `redactor` |
| **Abierta** | | | |
| 13 | Otra cosa: cuéntame | El dueño escribe lo que necesita y se crea un agente a medida | `a-medida` |

Cómo agrupar las cuatro preguntas: (a) Comunicación 1–3 + «ninguna de estas», (b) Números 4–7, (c) Tiempo y orden 8–10 + «ninguna», (d) Investigación y documentos 11–12 + «Otra cosa: cuéntame» + «ninguna». Si marca «Otra cosa», pide que lo describa en una frase y un ejemplo real.

Después de la pregunta 1, confirma en una línea: «Entonces tu secretaria se encargará de: …». Si marcó más de cinco, pide que ordene las tres más urgentes; las demás se activan igual pero la prueba final se hace con la primera.

## Pregunta 2 · El negocio

- **¿Cómo se llama el negocio y a qué se dedica?** Si da web o redes, léelas y confirma lo entendido en una línea.
- **¿Cuántas personas lo usarán?** solo yo / yo y un equipo pequeño / equipo mediano o grande.
- **País y moneda.** Solo si no se dedujo de la web o de un archivo.

## Pregunta 3 · Un caso real

«Cuéntame un caso de la última semana donde habrías querido una secretaria para [la opción #1 que marcó]». Se guarda como `caso_de_prueba` y se usa en la prueba final.

## Pregunta 4 · Herramientas (solo las que correspondan)

Pregunta únicamente por las herramientas que necesitan las opciones marcadas:

| Si marcó… | Pregunta |
|---|---|
| 1 WhatsApp | ¿Usas la API de WhatsApp Business (número conectado a Meta) o la app normal de WhatsApp Business del teléfono? Con la API se conecta el MCP; con la app normal la secretaria prepara los mensajes y tú los envías. |
| 2 Correo | Gmail / Outlook / otro |
| 4, 5, 6, 7 | Excel en el computador / Google Sheets / ambos / todavía no uso hojas |
| 8 Agenda | Google Calendar / Outlook / calendario del teléfono / ninguno |
| 9, 10, 12 | Notion / Drive / carpetas en el computador / papel o WhatsApp |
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

Solo si el dueño tiene poco tiempo. Nunca menos de tres: (1) para qué la quiere, (2) nombre y rubro del negocio, (3) herramientas que usa. Lo demás toma el valor por defecto (profesional, de tú, solo prepara, nombre sugerido) y se dice al mostrar el perfil para que lo corrija.

## Cómo conducir la entrevista

- Confirma con una línea lo que entendiste después de cada bloque, no después de cada pregunta.
- Si una respuesta es vaga («organizar todo»), pide un ejemplo concreto.
- No expliques la tecnología (MCP, agentes). Di «conectar tu WhatsApp», «dejar lista a la que revisa tu Excel».
- Si el dueño no sabe una respuesta, escribe «por confirmar» en el perfil. No la inventes (regla R2).
