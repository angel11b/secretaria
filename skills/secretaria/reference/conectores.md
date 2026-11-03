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

Archivos locales (Excel, CSV, PDF, Word) **no necesitan conector**: se trabajan directamente con las herramientas de archivo. Dilo, porque muchos dueños creen que necesitan conectar algo para empezar.

## 2. Cuando falta algo

Orden de búsqueda, de más seguro a menos seguro:

1. **Registro de conectores del propio producto.** Usa `SearchMcpRegistry` con 2–3 palabras de la categoría y el nombre de la herramienta que el dueño dijo, y luego `SuggestConnectors` para que aparezca el botón de conectar. Es lo preferido porque la autorización la hace el dueño en pantalla.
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

Cada categoría queda en la tabla «Conectores y herramientas» del perfil con su estado: `Conectado`, `Falta` (con lo que haría falta) o `No se usará`. En el mensaje final, nombra las herramientas conectadas bajo el título «Conectores y herramientas», para que el dueño vea con qué trabaja su secretaria.
