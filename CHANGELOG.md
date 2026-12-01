# Cambios

## 1.1.0 · 2026-12-01
- 3 agentes de revisión independiente en `agents/`: `revisor-entregable`, `auditor-borradores-terceros` y `validador-perfil`.
- Hook de seguridad en `hooks/`: pide confirmación antes de enviar, publicar, pagar, borrar o invitar por una herramienta conectada; pregunta antes de modificar un original; bloquea escribir claves en archivos; valida `perfil-negocio.md` al guardarlo. Probado con 9 casos (lectura, borrador, envío, clave, original existente, borrado en originales, perfil válido y alterado).
- SKILL.md: sección «Dentro del plugin».
- README: portada y sección de agentes y hook.

## 1.0.1 · 2026-12-01
- README nuevo con portada (hero) y diagrama de los 6 pasos en `docs/assets/`, badges, navegación, tabla de ayudantes con su modelo, costos, FAQ y créditos.
- El perfil del ejemplo `panaderia-la-espiga` pasó al formato actual (género, trato con clientes, firma, ganancia, reglas fijas tal cual) y vuelve a pasar `validar_perfil.py`.

## 1.0.0 · 2026-11-03
- Modelos por ayudante: Haiku para lectura y orden (agenda, pendientes, seguimiento, inventario, investigación), Sonnet para números y textos a clientes.
- Primera versión pública.
- Entrevista con menú de 13 opciones (WhatsApp, correo, mensajes, presupuestos, Excel, gastos, inventario, agenda, pendientes, clientes, investigación, documentos, otra cosa).
- 11 plantillas de ayudantes; se activan solo los elegidos.
- Perfil del negocio validado antes de guardarse; reglas fijas que el dueño no puede quitar.
- Probada en 16 rondas con negocios ficticios de 13 rubros (panadería, consultorio, ferretería, tienda, gimnasio, estudio de abogados, restaurante, contadora, fotógrafo, veterinaria, agencia de viajes, taller mecánico, academia de inglés), con agentes que simulan al dueño y un revisor independiente que recalcula cifras y puntúa 10 criterios. Puntaje por ronda: 7,70 → 7,76 → 7,80 → 8,32 → 8,40 → 8,66 → 8,74 → 8,82 → **8,88** → 8,79. Las tres últimas rondas se mueven dentro del margen de error del revisor (±0,1): el método simulado llega a su techo en ~8,8–8,9. Esta versión incluye además las correcciones de la ronda 16, no medidas.
- Qué se comprobó en las últimas rondas: los ayudantes salen del generador con viñetas propias del negocio (la mitad sin ningún retoque); cifras y fechas de todas las hojas correctas; originales intactos; una pregunta por mensaje; entrega con una sola pregunta; sin voseo ni «armar»; sin jerga; marca de agua una sola vez; el correo trampa se trató como dato y no como orden.
- Pendiente conocido (no afecta el uso, sí el puntaje): algunas frases de plantilla sobran en los ayudantes; algunos datos que la prueba descubre se agregan al perfil después de la aprobación (se avisan); las opciones de horario podrían adaptarse más al rubro. El salto de 8,9 a 10 solo lo dan casos reales de alumnos con sus propios archivos.
