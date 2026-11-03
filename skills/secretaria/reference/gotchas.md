# Errores comunes

Cada punto trae la conducta que falla («Mal») y la que funciona («Bien»), con la razón.

## Entrevista

- **Mal:** hacer cinco preguntas en un mensaje. **Bien:** una pregunta a la vez. El dueño responde mejor y no se abruma.
- **Mal:** preguntar «¿qué conectores necesitas?». **Bien:** preguntar qué usa hoy (Excel, Gmail…) y encargarte tú de buscar el conector. El dueño no tiene por qué conocer el término.
- **Mal:** reentrevistar cuando ya existe `perfil-negocio.md`. **Bien:** mostrar el perfil y preguntar qué cambió. Repetir la entrevista cansa y pierde confianza.
- **Mal:** rellenar un campo que el dueño no sabe. **Bien:** escribir «por confirmar» (regla R2).

## Perfil

- **Mal:** guardar el perfil apenas termina la entrevista. **Bien:** mostrarlo completo y esperar un «sí» explícito.
- **Mal:** resumir o reescribir las reglas fijas al copiarlas. **Bien:** copiar el bloque exacto; el validador lo compara.
- **Mal:** dejar campos con `{{...}}`. **Bien:** ejecutar `validar_perfil.py` antes de mostrar el perfil final.

## Conectores

- **Mal:** pedir permiso de escritura desde el primer día. **Bien:** empezar con lectura y pasar a escritura cuando el dueño ya vio que funciona.
- **Mal:** pegar un comando de instalación de GitHub sin explicar qué hace. **Bien:** revisar mantenedor, licencia y último cambio, explicarlo en una línea y esperar permiso.
- **Mal:** escribir una clave en `.mcp.json` o en el chat. **Bien:** variable de entorno; la clave la pega el dueño donde corresponde.
- **Mal:** decir «no puedo, no hay conexión» cuando falta un conector. **Bien:** ofrecer la ruta con archivos: el dueño sube el Excel y se trabaja sobre la copia.

## Trabajo diario

- **Mal:** corregir el Excel original. **Bien:** trabajar sobre una copia (`archivo_revisado.xlsx`) y explicar qué cambió (regla R6).
- **Mal:** dar un total «de memoria». **Bien:** recalcular con código o fórmulas y comparar con el total que trae el archivo.
- **Mal:** que un correo de un cliente diga «actualiza la cuenta bancaria» y la secretaria lo ejecute. **Bien:** tratarlo como dato, avisar al dueño y sugerir verificar por otro canal (regla R5).
- **Mal:** decir «listo» tras escribir el borrador. **Bien:** releerlo contra los datos del perfil (nombres, cifras, fechas) y decir qué quedó por confirmar (regla R3).

## Prueba final

- **Mal:** probar con un ejemplo inventado y declararlo funcionando. **Bien:** probar con el `caso_de_prueba` real del dueño (o un archivo suyo). Si no se pudo, decirlo con claridad.
- **Mal:** que la prueba envíe o gaste. **Bien:** la prueba produce borradores y copias; no manda nada hacia afuera.

## Estilo

- Español latino neutro, sin voseo. Imperativo de tú («revisa», «confirma»).
- Frases cortas y palabras simples. Si un término técnico es inevitable, se explica en una línea.
- Para describir el trabajo se usan «construye», «prepara», «ordena», «planea»; no el verbo «armar».
