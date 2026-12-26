# Manual de oncología molecular

Aquí se juntan los apuntes, mapas conceptuales, reflexiones y análisis críticos de literatura del comité. Cada nota es un archivo de texto breve, con los mismos datos al inicio, para que después alimente una referencia en línea de consulta rápida.

| Carpeta | Qué va aquí | Plantilla |
|---|---|---|
| [apuntes](apuntes/) | Un tema por nota: un gen, una alteración, un fármaco, una técnica | [Apunte](apuntes/plantilla.md) |
| [mapas-conceptuales](mapas-conceptuales/) | Relaciones entre conceptos y rutas de decisión | [Mapa](mapas-conceptuales/plantilla.md) |
| [reflexiones](reflexiones/) | Opiniones, dudas y aprendizajes del comité | [Reflexión](reflexiones/plantilla.md) |
| [analisis-critico](analisis-critico/) | Evaluación de un artículo | [Análisis](analisis-critico/plantilla.md) |

## Agregar una nota

**Con Claude.** En el proyecto del comité, escribe o pega lo que tengas, aunque esté desordenado, y pide: "agrega esto al manual de oncología molecular". Claude elige la carpeta, le da formato y te muestra el cambio.

**En GitHub.**

1. Abre la plantilla de la tabla y usa el botón **Copy raw file** para copiarla.
2. Vuelve a la carpeta y elige **Add file > Create new file**.
3. Ponle un nombre corto, en minúsculas, sin tildes ni espacios y terminado en `.md`, como `met-exon-14.md`.
4. Pega la plantilla, complétala y presiona **Commit changes**.

## Datos al inicio de cada nota

Van entre las dos líneas `---`. Son los que permitirán buscar y filtrar en la referencia en línea.

| Dato | Qué se escribe |
|---|---|
| `titulo` | El tema, como alguien lo buscaría |
| `tipo` | `apunte`, `mapa`, `reflexion` o `analisis`. Ya viene en la plantilla |
| `resumen` | La respuesta en una o dos frases. Es lo primero que se verá en una consulta |
| `biomarcadores`, `tumores`, `farmacos` | Listas entre corchetes: `[MET, EGFR]`. Si no aplica, `[]` |
| `literatura` | ID del [índice de literatura](../literatura/indice.csv): `[LIT-0001]` |
| `autor` | Quién la escribió |
| `actualizado` | Fecha del último cambio de contenido: `2026-12-26` |
| `revisado_por`, `revisado` | Quién la revisó y en qué fecha. Vacíos mientras sea borrador |

Los textos de `titulo` y `resumen` van entre comillas.

## Reglas

1. **Ningún dato de pacientes.** Un caso no se cuenta aquí, ni siquiera sin nombre. Se escribe lo aprendido en términos generales. Rigen las reglas de [PRIVACIDAD.md](../PRIVACIDAD.md).
2. **Las notas sin revisar son borradores.** Solo las que tengan `revisado_por` y `revisado` pasan a la referencia en línea. Si el contenido cambia, se revisa de nuevo.
3. **Toda afirmación clínica lleva su fuente:** un ID del índice de literatura o un DOI.
4. **No se suben PDF ni imágenes.** Los PDF van en la carpeta de literatura de Drive. Las fotos de esquemas y los borradores en Word van en la [carpeta del manual en Drive](https://drive.google.com/drive/folders/1nPAw6ltlxW_xk6EN3Y6DgOohE1Bpxvmo). Aquí los mapas se escriben como texto.
5. **No se copian textos ni figuras de los artículos.** Se resumen con palabras propias.

## Referencia en línea

`scripts/generar_referencia.py` arma la [página con buscador](https://claude.ai/artifact/DWjHNxbX38iB4mjgGboFbF) que reúne las notas revisadas, el manual de NGS, la escala ESCAT y el índice de literatura. Es una copia: no cambia sola. Después de aprobar notas nuevas hay que generarla y publicarla otra vez, o pedírselo a Claude. Por ahora solo Jaime tiene acceso.

## Material que ya existe

No se duplica aquí, solo se enlaza:

- [Cómo leer un informe de NGS](../normativa/manual-interpretacion-ngs.md)
- [Escala ESCAT](../normativa/escala-escat.md)
- [Índice de literatura](../literatura/README.md)
- [Líneas de investigación](../lineas-investigacion/README.md): cuando una reflexión se convierte en una pregunta de estudio, se anota allí.
