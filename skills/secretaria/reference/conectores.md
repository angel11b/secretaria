# Conectores y herramientas

La secretaria trabaja por **categorías**, no por productos. El dueño dice qué usa; tú buscas el conector de esa herramienta. Nunca recomiendes una marca sobre otra: pregunta qué usa y conecta eso.

## 1. Inventario (solo lectura)

Antes de proponer nada, revisa qué herramientas hay en la sesión y construye la tabla **Conectado / Falta**. En este paso no se lee ningún dato del negocio; solo se mira qué existe.

| Categoría | Para qué la usa la secretaria | Cómo reconocer que está conectada |
|---|---|---|
| WhatsApp | Números, plantillas, envíos aprobados; lectura vía receptor | Herramientas `mcp__WhatsApp_business_MCP__*` (ver `whatsapp.md`). Si faltan: `SearchMcpRegistry` ["whatsapp business", "meta"] → `SuggestConnectors` |
| Hojas de cálculo | Revisar, limpiar y calcular tablas | Herramientas de hojas de cálculo en línea, o archivos `.xlsx`/`.csv` que el dueño sube |
| Correo | Leer, ordenar y dejar borradores | Herramientas de correo (buscar, leer, crear borrador) |
| Calendario | Ver disponibilidad, crear recordatorios | Herramientas de calendario (listar, crear evento) |
| Documentos y archivos | Guardar presupuestos, actas, resúmenes | Herramientas de almacenamiento o de documentos |
| Pendientes y notas | Listas de tareas, seguimiento | Herramientas de tareas, notas o base de datos de proyectos |
| Investigación | Buscar datos actuales de clientes, proveedores, precios | Búsqueda web y lectura de páginas (casi siempre ya existe) |

Para detectar, busca en la lista de herramientas por palabras de la categoría («sheets», «calendar», «mail», «drive», «notion», «search»). Si la sesión carga herramientas bajo demanda, usa `ToolSearch` con esas palabras.

Nunca escribas «busqué» si no llamaste a nada: si el estado sale de lo que dijo el dueño, la celda dice «según lo que me dijiste, no está conectado». «Conectado (otra cuenta)» solo se usa cuando una herramienta **respondió** con datos de otra persona en esta sesión (un nombre de negocio, un correo). Ver una herramienta en la lista no basta: sin esa evidencia, la fila es «Falta». Y nunca llames a Notion, Drive, Sheets o correo solo para averiguar de quién son: se pregunta al dueño. Anota en la celda «Detalle» de cada fila «Falta» **qué buscaste** («busqué herramientas de calendario: no hay ninguna») y, si existe una con otra cuenta, usa «Conectado (otra cuenta)». Así el dueño y quien revise saben que se miró, no se supuso.

Archivos locales (Excel, CSV, PDF, Word) **no necesitan conector**: se trabajan directamente con las herramientas de archivo. Dilo, porque muchos dueños creen que necesitan conectar algo para empezar.

## 2. Cuando falta algo

Orden de búsqueda, de más seguro a menos seguro:

1. **Registro de conectores del propio producto.** Usa `SearchMcpRegistry` con 2–3 palabras de la categoría y el nombre de la herramienta que el dueño dijo, y luego `SuggestConnectors` para que aparezca el botón de conectar. Es lo preferido porque la autorización la hace el dueño en pantalla. Si esas herramientas no existen en la sesión o no encuentran la herramienta, no digas «cuando esté disponible»: dale la ruta en palabras: «En Claude entra a Configuración → Conectores, busca "Google Calendar", pulsa Conectar y autoriza con tu cuenta; cuando lo hagas me avisas y lo pruebo en solo lectura». Mientras tanto ofrece la ruta con archivos.
   Si la herramienta existe pero con la cuenta de otra persona (la hoja de otro negocio), la fila es «Conectado (otra cuenta): falta conectar la del dueño», no «Falta» a secas.
2. **Servidor MCP publicado en GitHub.** Si el registro no tiene la herramienta, busca en la web («mcp server <herramienta> github»). Antes de proponerlo revisa y muestra al dueño: quién lo mantiene, licencia, fecha del último cambio, qué permisos pide y si está oficialmente publicado por la empresa de esa herramienta. Prefiere los oficiales. Descarta los abandonados (sin cambios en más de un año) o que pidan permisos que la tarea no necesita.
3. **Puente de automatización** (si el dueño ya usa uno), para herramientas sin conector directo.
4. **Sin conexión.** Funciona igual con archivos: el dueño exporta o sube el archivo y la secretaria trabaja sobre la copia.

Nunca instales ni ejecutes nada de GitHub sin permiso del dueño, y no pegues comandos de instalación sin explicar qué hacen en una línea.

## 3. Configuración propuesta (`.mcp.json`)

Si el dueño aprueba un servidor MCP externo, propón un bloque como este y deja que él lo pegue o lo apruebe. Las claves van como variables de entorno, **nunca escritas en el archivo** (regla R4):

```json
{
  "mcpServers": {
    "nombre-de-la-herramienta": {
      "command": "npx",
      "args": ["-y", "paquete-oficial-del-servidor"],
      "env": { "API_KEY": "${NOMBRE_DE_LA_VARIABLE}" }
    }
  }
}
```

Explícale al dueño en una frase dónde obtiene la clave y que la guarde él, sin pegarla en el chat.

## 4. Permisos mínimos

Pide siempre el permiso más pequeño que sirva para la tarea. Para la mayoría de los dueños empieza con **lectura**; la escritura se activa cuando el dueño ya vio funcionar la lectura. Un correo o calendario conectado solo para leer es una conexión completamente útil: la secretaria prepara borradores en archivos y el dueño decide.

## 5. Registro en el perfil

Cada categoría **de una opción marcada** queda en la tabla «Conectores y herramientas» del perfil con uno de cinco estados, sin mezclarlos:
- `Conectado`: hay conector y funciona (se probó).
- `Con archivos`: no necesita conector; el dueño sube o pega el archivo y se trabaja sobre copia (Excel local, WhatsApp app normal, correo pegado).
- `Falta`: hace falta conectar; la celda «Detalle» dice qué y cómo (botón o ruta en la app).
- Calendario del teléfono, agenda de papel, WhatsApp app normal: son `Con archivos`, con el detalle «en tu teléfono: te dejo los eventos/mensajes listos para que los pongas tú»; nunca `Falta`, porque no hay nada que conectar.
- `Conectado (otra cuenta)`: existe la herramienta pero con la cuenta de otra persona; se dice «falta conectar la tuya» y no se usan sus datos.
- `No se usará`: solo para lo que el dueño excluyó con palabras («no toques el correo»).

En las filas `Con archivos` no nombres herramientas que el dueño no usa (Google Sheets, Notion…); el «qué busqué» solo va en filas `Falta`. Las categorías que simplemente no marcó no van en la tabla ni en el mensaje final. Nunca escribas «Conectado … sin conector»: eso es `Con archivos`.
