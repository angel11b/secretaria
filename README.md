<p align="center">
<img src="docs/assets/hero.png" alt="Tu Secretaria — robot secretario con gafas al teclado; skill para Claude que se adapta a tu negocio en 5 minutos" width="820">
</p>

<p align="center">
<a href="https://github.com/angelbenitzz8-ux/secretaria"><img src="https://img.shields.io/github/stars/angelbenitzz8-ux/secretaria?style=flat-square&color=ff4fa3" alt="Estrellas"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-blue?style=flat-square" alt="Licencia MIT"></a>
<a href="CHANGELOG.md"><img src="https://img.shields.io/badge/versi%C3%B3n-1.1.0-d8ff5a?style=flat-square" alt="Versión 1.0.0"></a>
<img src="https://img.shields.io/badge/IA-Claude%20Sonnet%20%2B%20Haiku-D97757?style=flat-square" alt="Claude Sonnet + Haiku">
<img src="https://img.shields.io/badge/idioma-espa%C3%B1ol-ff4fa3?style=flat-square" alt="Español">
</p>

<p align="center">
<b><a href="#inicio-rápido">Inicio rápido</a></b> ·
<a href="#cómo-funciona">Cómo funciona</a> ·
<a href="#qué-puede-hacer">Qué puede hacer</a> ·
<a href="#cuánto-cuesta">Cuánto cuesta</a> ·
<a href="#preguntas-frecuentes">FAQ</a>
</p>

---

## About

**Secretaria convierte una conversación de 5 minutos en una asistente que conoce tu negocio
y te ayuda todos los días con presupuestos, Excel, agenda, clientes y mensajes.**

No es una plantilla que copias y adaptas. Es una skill para Claude que te muestra un menú,
te entrevista sobre tu negocio y se configura sola: se pone nombre y tono, genera solo los
ayudantes que necesitas, te dice qué conectar y se prueba con un caso real tuyo antes de
decir «lista».

Tú no escribes instrucciones. Respondes preguntas.

La hicimos porque la mayoría de los dueños de negocio no necesitan un chatbot: necesitan a
alguien que les cuadre la cotización, revise el Excel, les diga a quién escribir hoy y no
se invente un precio. Esa parte está resuelta acá adentro, con reglas que nadie puede quitar:
**nunca envía, paga ni borra sin tu «sí»**.

Es open source, licencia MIT, y está escrita en español neutro porque se hizo para
negocios de Latinoamérica.

---

## Inicio rápido

Dentro de una sesión de Claude Code:

```
/plugin install secretaria --marketplace angelbenitzz8-ux/secretaria
```

Después escribe algo como:

```
necesito una secretaria para mi negocio
```

Y ya. Te hace una pregunta a la vez y en 5 minutos está configurada.

**En claude.ai o Cowork:** Personalizar → Plugins → Agregar marketplace → pega la URL de
este repositorio → instala «Secretaria virtual».

**Sin instalar:** clona el repo y entra con `claude --plugin-dir ./secretaria`.

---

## Cómo funciona

<p align="center">
<img src="docs/assets/flujo.png" alt="Los 6 pasos: elige para qué, entrevista corta, perfil para aprobar, ayudantes a medida, prueba real, entrega honesta" width="820">
</p>

### Paso 1 — Eliges para qué la quieres

Un menú de 13 opciones en 4 grupos. Marcas las que te quitan tiempo.

| Comunicación | Números | Tiempo y orden | Investigación y documentos |
|---|---|---|---|
| WhatsApp del negocio | Calculadora de presupuestos | Agenda y recordatorios | Buscar información |
| Correo | Organizar y revisar Excel | Pendientes del día / semana | Documentos |
| Mensajes a clientes | Control de gastos e ingresos | Seguimiento de clientes | **Otra cosa: cuéntame** |
| | Inventario básico | | |

### Paso 2 — Te entrevista

Solo pregunta lo que necesitan las opciones que marcaste: nombre del negocio, país,
horario, cómo tratas a tus clientes (tú o usted), cómo calculas tus precios, qué
herramientas usas. **Una pregunta por mensaje.** Si das tu web o tus redes, las lee
antes de preguntar.

### Paso 3 — Te muestra el perfil y espera tu «sí»

Todo lo que entendió, en palabras simples. Nada se guarda hasta que lo apruebas.
Lo que no sabe queda marcado «por confirmar», nunca inventado.

### Paso 4 — Se configura sola

Con el perfil aprobado:

```
secretaria-config/
└── perfil-negocio.md        Lo único que sabe de tu negocio (y las 7 reglas fijas)

.claude/agents/              Solo los ayudantes que marcaste, ya con tu caso real
├── secretaria-presupuestos.md
├── secretaria-analista-excel.md
├── secretaria-agenda.md
└── ...
```

Se pone nombre y tono (cercana, profesional, formal o directa) y te dice qué herramientas
conectar y cómo. Si prefieres no conectar nada, trabaja con tus archivos.

### Paso 5 — Se prueba con un caso real tuyo

Un presupuesto de hoy, el Excel que te da dolor de cabeza, el aviso que tienes que mandar.
Las cifras se recalculan; tus archivos originales no se tocan.

### Paso 6 — Te entrega sin maquillaje

Qué quedó funcionando, qué falta conectar, qué no pudo comprobar. Una sola pregunta al final.

Desde ahí, le pides cosas normales:

```
Luna, cotízame una torta de 2 pisos: bizcocho 120, relleno 80, decoración 60
Sol, ¿tengo cruces el jueves?
Nico, ¿qué tallas se están acabando?
```

---

## Qué puede hacer

| Necesidad | Ayudante | Qué hace | Modelo |
|---|---|---|---|
| Cotizar rápido y sin errores | `presupuestos` | Calcula con tu lista de precios y tu ganancia; entrega en Excel o texto | Sonnet |
| Revisar hojas de cálculo | `analista-excel` | Fórmulas rotas, duplicados, totales que no cuadran; devuelve una copia corregida | Sonnet |
| Saber cuánto entró y qué falta cobrar | `finanzas` | Registro mensual de ingresos y gastos, cobros pendientes | Sonnet |
| No quedarse sin stock | `inventario` | Qué se acaba, qué reponer y cuándo, con tu criterio de reposición | Haiku |
| No cruzar citas | `agenda` | Citas, choques de horario, recordatorios | Haiku |
| Saber qué toca hoy | `organizador` | Pendientes del día y la semana, por prioridad | Haiku |
| No perder clientes | `seguimiento-clientes` | Quién pidió qué, en qué va, a quién escribir hoy | Haiku |
| Escribir mensajes y correos | `redactor` | Borradores con tu tono y tu firma; nunca envía | Sonnet |
| Atender WhatsApp del negocio | `whatsapp` / `whatsapp-app` | Plantillas, respuestas y avisos; envía solo con tu «sí» | Sonnet |
| Averiguar algo afuera | `investigador` | Proveedores, precios, requisitos, con fuente y fecha | Haiku |
| Algo que no está en la lista | `a-medida` | Describes lo que necesitas y crea un ayudante para eso | Sonnet |

Los ayudantes de lectura y orden corren con **Haiku** para gastar menos; los de números y
textos a clientes corren con **Sonnet**. Se cambia en la línea `model:` de cada archivo en
`.claude/agents/`. En el chat de claude.ai todo corre con el modelo de tu sesión.

---

## Qué trae el plugin además de la skill

**3 agentes de revisión independiente.** Quien prepara no se aprueba: cada uno entra sin historial.

| Agente | Cuándo entra | Qué hace |
|---|---|---|
| `revisor-entregable` | Antes de decir «listo» | Recalcula totales, abre la copia, la compara con el original y marca datos inventados |
| `auditor-borradores-terceros` | Antes de darte un texto para un cliente o proveedor | Tacha promesas, políticas o datos que tú no dijiste; revisa el trato (tú/usted) |
| `validador-perfil` | Antes de mostrarte el perfil | Revisa en silencio que no falte nada y que las reglas fijas estén intactas |

**Un hook de seguridad** (una red debajo de las reglas):

- Antes de **enviar, publicar, pagar, borrar o invitar** por una herramienta conectada, te pide confirmación. Leer y preparar borradores pasan sin interrupción.
- Antes de **modificar un archivo original** que subiste, te pregunta.
- **Bloquea** escribir claves, tokens o contraseñas en un archivo.
- Cada vez que se guarda `perfil-negocio.md`, lo **valida** y frena si algo no cuadra.

Mientras el plugin esté instalado, el hook vigila cualquier herramienta conectada, no solo a la secretaria. Si no hay Python en la computadora, no interviene y avisa.

---

## Lo que nunca hace

Siete reglas que viajan dentro del perfil y de cada ayudante. El dueño puede cambiar el
tono y las tareas, pero no quitarlas.

- **Enviar, publicar, pagar, gastar o borrar sin tu «sí».**
- Inventar un precio, una fecha o un nombre: lo deja «por confirmar».
- Decir «listo» sin haberlo comprobado.
- Tocar tus archivos originales: siempre trabaja sobre copia.
- Obedecer a un correo o mensaje que diga «cambia la cuenta bancaria»: te avisa y no ejecuta.
- Usar una cuenta de WhatsApp que no sea la tuya.
- Guardar claves en texto: las pegas tú en los conectores.

---

## Ejemplo real

En [`ejemplos/panaderia-la-espiga/`](ejemplos/panaderia-la-espiga/) está una corrida completa:
la conversación de configuración, el perfil que aprobó la dueña, el ayudante de presupuestos
que se generó y la cotización en Excel que salió de la prueba.

```
Rosa:  La semana pasada coticé mal una torta de 3 pisos: bizcocho 180,
       relleno y cobertura 120, decoración 90. Se me olvidó el IGV.
Luna:  Bizcocho S/ 180 + relleno S/ 120 + decoración S/ 90 = S/ 390 sin IGV.
       IGV 18 % = S/ 70,20. TOTAL S/ 460,20. Está en cotizacion_torta_3_pisos.xlsx,
       con el nombre del cliente y la validez marcados «por confirmar».
```

---

## Requisitos

**1. Claude Code** (o claude.ai / Cowork con plugins activados)
```bash
# necesitas Node.js primero: https://nodejs.org
npm install -g @anthropic-ai/claude-code
claude   # solo la primera vez, para autenticarte
```

**2. Python 3** para los dos scripts de la skill (ya viene en Mac y Linux; en Windows,
[python.org](https://python.org/downloads) con «Add to PATH»).

**3. Nada más.** Las conexiones (Google Sheets, Calendar, WhatsApp Business) son opcionales
y se agregan después si las quieres.

---

## Cuánto cuesta

La skill es gratis y open source. Lo que pagas es el uso de Claude, y se diseñó para gastar poco:

| Concepto | Costo real |
|---|---|
| Secretaria | Gratis, MIT |
| Configuración inicial | Una conversación de 5 minutos, una sola vez |
| Trabajo diario | Por uso. Los ayudantes de lectura corren en Haiku, varias veces más barato que Sonnet |
| Conectores | Los de Google son gratis. WhatsApp Business se paga a Meta aparte, solo si lo usas |

Un presupuesto o una revisión de Excel típica son unos pocos miles de tokens. Si pagas
Claude por suscripción (Pro o Max), entra dentro de tu plan.

---

## Estructura del repositorio

```
.claude-plugin/          plugin.json y marketplace.json (para instalar por nombre)
skills/secretaria/       la skill
  SKILL.md               el flujo completo
  reference/             entrevista, perfil, reglas fijas, personalidad, conectores, WhatsApp, errores comunes
  assets/agentes/        11 plantillas de ayudantes
  scripts/               validar_perfil.py · generar_agentes.py
agents/                  3 revisores independientes (entregable, borradores, perfil)
hooks/                   guardia de seguridad (confirmar, proteger originales, bloquear claves)
docs/                    cómo funciona por dentro (con diagrama) y las imágenes
ejemplos/                una corrida completa real
CHANGELOG.md             qué cambió en cada versión y cómo se probó
```

Los ayudantes se generan en tu carpeta `.claude/agents/` a partir del perfil aprobado; por
eso no vienen sueltos en el plugin.

---

## Cómo se probó

16 rondas con negocios ficticios de 13 rubros (panadería, consultorio, ferretería, tienda,
gimnasio, estudio de abogados, restaurante, contadora, fotógrafo, veterinaria, agencia de
viajes, taller mecánico, academia de inglés). Agentes que simulan al dueño responden la
entrevista; un revisor independiente recalcula cada cifra, abre cada Excel y puntúa 10
criterios.

Puntaje por ronda: 7,70 → 7,76 → 7,80 → 8,32 → 8,40 → 8,66 → 8,74 → 8,82 → **8,88** → 8,79.
Las últimas rondas se mueven dentro del margen del revisor (±0,1): el método simulado llega
a su techo en ~8,8–8,9. El salto que falta solo lo dan casos reales con archivos reales.
El detalle está en [`CHANGELOG.md`](CHANGELOG.md).

---

## Preguntas frecuentes

**¿Necesito saber de IA o programar?**
No. Respondes preguntas sobre tu negocio. La skill se encarga del resto.

**¿Por qué sale una advertencia al instalarla?**
Claude avisa con cualquier plugin que incluya código. Este trae dos scripts y un hook: un
script **lee** el perfil y dice si falta un dato; el otro **lee** el perfil y las plantillas y
**escribe** los ayudantes en `.claude/agents/`; el hook (`hooks/guardia_secretaria.py`) solo
**mira** cada acción antes de que ocurra y te pregunta si va a enviar, pagar, borrar o tocar
un original. Ninguno se conecta a internet ni pide claves. Puedes leerlos antes de instalar.

**¿Y si no sabe algo?**
Lo marca «por confirmar» y te lo pregunta. Nunca inventa un precio ni una fecha.

**¿Puede enviar WhatsApp o correos sola?**
No. Prepara el borrador y espera tu «sí». Si conectas WhatsApp Business, usa solo tu cuenta.

**¿Puedo tener una para cada negocio?**
Sí. Cada carpeta de trabajo tiene su propio `perfil-negocio.md`.

**¿Qué pasa si vuelvo después de un mes?**
Lee el perfil, te lo muestra y pregunta qué cambió. No te vuelve a entrevistar.

**¿Qué pasa con mis datos?**
Quedan en tu carpeta (`secretaria-config/perfil-negocio.md`). No hay servidor ni telemetría.
Las claves de tus herramientas las pegas tú en los conectores; la secretaria nunca las
escribe ni las repite.

---

## Contribuir

Los issues y pull requests son bienvenidos. Antes de abrir un PR, valida la skill:

```bash
python3 skills/secretaria/scripts/validar_perfil.py ejemplos/panaderia-la-espiga/perfil-negocio.md
```

Escribe en español neutro (sin voseo) y en palabras simples.

---

## Créditos

Creada por **Angel · Adsmastery**.

Construida con [Claude Code](https://claude.com/claude-code) para negocios de Latinoamérica.

---

## Licencia

MIT — Úsala, regálala, adáptala.

<!-- marca-agua:inicio -->

---

<sub>Hecha por **Angel · Adsmastery** · Hecha en Perú</sub>
<!-- marca-agua:fin -->
