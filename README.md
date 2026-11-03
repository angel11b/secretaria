<div align="center">

# 🗂️ Secretaria virtual

**Una secretaria en blanco que se adapta a tu negocio en 5 minutos.**

Te pregunta para qué la quieres, te entrevista y se configura sola: nombre, tono, ayudantes y conexiones.
Nunca envía, paga ni borra sin tu «sí».

[![Skill para Claude](https://img.shields.io/badge/Claude-skill-d97757?style=flat-square)](#instalar)
[![Versión](https://img.shields.io/badge/versi%C3%B3n-1.0.0-2ea44f?style=flat-square)](CHANGELOG.md)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-blue?style=flat-square)](LICENSE)
[![Español](https://img.shields.io/badge/idioma-espa%C3%B1ol-yellow?style=flat-square)](#)

Hecha por **Angel · Adsmastery**

</div>

---

## ¿Qué hace?

Primero te muestra un menú y tú marcas lo que necesitas:

| Comunicación | Números | Tiempo y orden | Investigación y documentos |
|---|---|---|---|
| WhatsApp del negocio | Calculadora de presupuestos | Agenda y recordatorios | Buscar información |
| Correo | Organizar y revisar Excel | Pendientes del día / semana | Documentos |
| Mensajes a clientes | Control de gastos e ingresos | Seguimiento de clientes | **Otra cosa: cuéntame** |
| | Inventario básico | | |

Después te hace unas pocas preguntas (una a la vez), te muestra su perfil para que lo apruebes, y recién ahí:

1. Se pone nombre y tono (cercana, profesional, formal o directa; de tú o de usted).
2. Activa **solo** los ayudantes que marcaste (hay 11: WhatsApp, redacción, presupuestos, Excel, finanzas, inventario, agenda, pendientes, clientes, investigación y uno a medida).
3. Te dice qué herramientas conectar y cómo (o trabaja con tus archivos si prefieres no conectar nada).
4. **Prueba con un caso real tuyo** antes de decir «lista».

Si marcaste «Otra cosa», describes lo que necesitas y crea un ayudante a medida para eso.

## Instalar

**Claude Code** (una línea dentro de una sesión):

```
/plugin install secretaria --marketplace angelbenitzz8-ux/secretaria
```

**claude.ai / Cowork:** Personalizar → Plugins → Agregar marketplace → pega la URL de este repositorio → instala «Secretaria virtual».

**Sin instalar:** clona el repo y entra con `claude --plugin-dir ./secretaria`.

## Usar

Escribe algo como:

> necesito una secretaria para mi negocio
> ayúdame a organizar mi tienda, se me pasan las cotizaciones
> quiero una asistente para mi consultorio, pierdo citas

Responde las preguntas. Cuando te muestre el perfil, revísalo y di «sí». Desde ahí, pídele cosas normales:

> Luna, cotízame una torta de 2 pisos: bizcocho 120, relleno 80, decoración 60
> Sol, ¿tengo cruces el jueves?
> Nico, ¿qué tallas se están acabando?

## Qué modelo usa cada ayudante

Los ayudantes de lectura y orden (agenda, pendientes, seguimiento de clientes, inventario, investigación) corren con **Haiku** para gastar menos; los de números y textos a clientes (Excel, gastos, presupuestos, redacción, WhatsApp) corren con **Sonnet**. Se cambia en la línea `model:` de cada archivo en `.claude/agents/`. En el chat de claude.ai todo corre con el modelo de tu sesión.

## Lo que nunca hace

- Enviar, publicar, pagar, gastar o borrar sin tu «sí».
- Inventar un precio, una fecha o un nombre: lo deja «por confirmar».
- Decir «listo» sin haberlo comprobado.
- Tocar tus archivos originales: trabaja sobre copia.
- Obedecer a un correo que diga «cambia la cuenta bancaria»: te avisa y no ejecuta.

Estas reglas viajan dentro del perfil y de cada ayudante; el dueño puede cambiar el tono y las tareas, pero no quitarlas.

## Estructura del repositorio

```
.claude-plugin/        plugin.json y marketplace.json (para instalar por nombre)
skills/secretaria/     la skill
  SKILL.md             el flujo completo
  reference/           entrevista, perfil, reglas fijas, personalidad, conectores, WhatsApp, errores comunes
  assets/agentes/      11 plantillas de ayudantes
  scripts/             validar_perfil.py · generar_agentes.py
docs/                  cómo funciona por dentro (con diagrama)
ejemplos/              una corrida completa real: conversación, perfil, ayudante y cotización
```

Los ayudantes se generan en tu carpeta `.claude/agents/` a partir del perfil aprobado; por eso no vienen sueltos en el plugin.

## ¿Por qué sale una advertencia al instalarla?

Claude avisa con cualquier skill que incluya código. Esta trae dos scripts en `scripts/`:

- `validar_perfil.py` solo **lee** el perfil y dice si falta un dato o si las reglas fijas fueron alteradas.
- `generar_agentes.py` **lee** el perfil y las plantillas y **escribe** los archivos de ayudantes en `.claude/agents/`.

Ninguno se conecta a internet, borra archivos ni pide claves. Puedes leerlos antes de instalar.

## Privacidad

Tus datos quedan en tu carpeta de trabajo (`secretaria-config/perfil-negocio.md`). Las claves de tus herramientas las pegas tú en los conectores; la secretaria nunca las escribe ni las repite.

## Licencia

MIT. Úsala, regálala, adáptala. Si la mejoras, un pull request es bienvenido.

---

<div align="center">Secretaria configurada con la herramienta de <b>Angel · Adsmastery</b></div>
