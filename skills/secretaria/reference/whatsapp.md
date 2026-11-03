# WhatsApp del negocio

Se lee solo si el dueño marcó la opción 1. Explica qué puede hacer la secretaria con WhatsApp, qué no, y cómo se conecta.

## Dos caminos según lo que use el dueño

| El dueño usa… | Qué hace la secretaria | Conector |
|---|---|---|
| **API de WhatsApp Business** (número conectado a Meta, apps de negocio) | Todo lo de abajo | MCP de WhatsApp Business (`mcp__WhatsApp_business_MCP__*`) |
| **App normal de WhatsApp Business** del teléfono | Redacta los mensajes, los deja listos para copiar y pegar, y lleva el seguimiento en una hoja | Ninguno; se trabaja con archivos |

Si no sabe cuál usa: si nunca pasó por Meta for Developers ni tiene «plantillas de mensaje» aprobadas, es la app normal.

**App normal:** el ayudante de WhatsApp se genera sin herramientas de la API y siempre en modo «solo prepara». Al dueño: «Con la app normal no puedo enviar; yo dejo el mensaje listo y tú lo envías». Nunca prometas envío ni recordatorios automáticos por este camino.

## Qué puede hacer con el MCP (camino API)

Herramientas en orden de uso. Las primeras tres son de solo lectura.

1. `whatsapp_biz_businesses` (list): muestra los portafolios y **pide elegir**; nunca asumas aunque haya uno solo. Si `profile_complete` es false, manda al `complete_profile_url` y espera.
2. `whatsapp_biz_phone_numbers`: números, estado (`linked` listo / `pending`), calidad y nombre visible. El dueño elige el número por su número, nunca se le pide un id.
3. `whatsapp_biz_list_templates`: plantillas aprobadas / pendientes / rechazadas.
4. `whatsapp_biz_create_template` y `whatsapp_biz_update_template`: la secretaria redacta la plantilla, la muestra, y solo con el «sí» del dueño la crea. Meta tarda en aprobarla; no se puede enviar hasta que esté `APPROVED`.
5. `whatsapp_biz_send_message`: la herramienta ya trae una puerta de confirmación (`confirm`). Flujo: primera llamada sin `confirm` → muestra el resumen al dueño → solo con su «sí» se repite con `confirm=true`. El destinatario siempre lo da el dueño.
6. `whatsapp_biz_onboarding_status`: para revisar el estado de webhooks y pagos **sin cambiar nada**. No uses `configure_webhooks` ni `subscribe_webhook` para «mirar»: escriben.

Reglas de la plataforma que hay que explicar al dueño en una línea cuando toque:
- **Ventana de 24 h:** texto libre solo llega si el cliente escribió en las últimas 24 h. Fuera de eso, solo plantillas aprobadas.
- Sin método de pago en la cuenta, los mensajes se aceptan pero probablemente no llegan: avisar y apuntar a `whatsapp_biz_configure_payments`.
- Los números de prueba de Meta no sirven para enviar.

## Qué NO puede hacer el MCP

**No lee la bandeja de entrada.** Para que la secretaria «revise WhatsApp» (ver lo que escriben los clientes) hace falta un **receptor de webhooks** que guarde los mensajes en algún lugar legible, normalmente una hoja de Google Sheets.

Cuando el dueño pida leer mensajes:
1. Revisa con `whatsapp_biz_onboarding_status` si ya hay un webhook configurado.
2. Si no hay, ofrece el módulo opcional: un receptor en una herramienta de automatización (la que el dueño ya use) que escriba cada mensaje entrante en una hoja. Si la skill `bot-whatsapp-crm` está disponible en la sesión, úsala para ese paso: ya tiene el flujo probado (Meta → Make → Google Sheets). Si no está, guía al dueño con el documento oficial de webhooks de Meta.
3. Una vez que exista la hoja, el agente `whatsapp` la lee como cualquier tabla: mensajes nuevos, quién escribió, qué pidió, qué falta responder.

Nunca prometas lectura de mensajes sin haber verificado que el receptor escribe filas reales.

## Reglas propias de este agente (además de las fijas)

- Nunca envía a un número que no dio el dueño, ni a listas.
- Una plantilla «aprobada» se verifica en el momento con `list_templates`; no se da por aprobada de memoria.
- En modo `prepara-y-envia-rutina`, solo envía las plantillas que el dueño marcó como de rutina en el perfil, y aun así muestra el resumen antes de cada envío.
- No da precios de mensajería de memoria: si pregunta, se consulta la página de precios oficial de Meta.

## Cómo se registra en el perfil

En la tabla «Conectores y herramientas»: `WhatsApp | Conectado | API, número +XX… elegido` o `WhatsApp | Falta | conectar WhatsApp de empresa (botón o Configuración → Conectores); receptor de mensajes opcional` o `WhatsApp | Con archivos | app normal: mensajes para copiar y pegar`.
