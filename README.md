# Secretaria virtual · Angel · Adsmastery

Una secretaria en blanco para tu negocio. Primero te pregunta **para qué la quieres** (WhatsApp, correo, presupuestos, Excel, gastos, inventario, agenda, pendientes, clientes, investigación, documentos u otra cosa), te entrevista 5 minutos y se configura sola: su nombre y tono, los agentes que necesita y las herramientas que hay que conectar. Antes de decir «lista», prueba con un caso real tuyo.

Nunca envía, publica, paga ni borra sin tu «sí».

## Instalar

**Claude Code (terminal)**, en una sola línea dentro de una sesión:

```
/plugin install secretaria --marketplace TU_USUARIO/secretaria
```

o en dos pasos desde la terminal:

```
claude plugin marketplace add TU_USUARIO/secretaria
claude plugin install secretaria@adsmastery
```

**claude.ai o Cowork:** Personalizar → Plugins → Agregar marketplace → pega la URL de este repositorio → instala «Secretaria virtual».

**Sin instalar nada:** clona el repo y entra con `claude --plugin-dir ./secretaria`.

## Usar

Escribe algo como «necesito una secretaria para mi negocio» o «ayúdame a organizar mi negocio». Responde las preguntas una por una. Cuando te muestre el perfil, revísalo y di «sí».

Después, pídele cosas normales: «revisa este Excel», «prepárame la cotización para Carlos», «ordena mi semana», «qué plantillas de WhatsApp tengo».

## Qué hay dentro

```
skills/secretaria/
  SKILL.md              el flujo completo
  reference/            entrevista, perfil, reglas fijas, personalidad, conectores, agentes, whatsapp, errores comunes
  assets/agentes/       11 plantillas de agentes (se activan solo los que elijas)
  scripts/              validar_perfil.py y generar_agentes.py
```

Los agentes se generan en tu carpeta `.claude/agents/` a partir del perfil aprobado; por eso no vienen como archivos sueltos en el plugin.

## Privacidad

Tus datos quedan en tu carpeta de trabajo (`secretaria-config/perfil-negocio.md`). Las claves de tus herramientas las pegas tú en los conectores; la secretaria nunca las escribe ni las repite.

---
Hecho por Angel · Adsmastery.
