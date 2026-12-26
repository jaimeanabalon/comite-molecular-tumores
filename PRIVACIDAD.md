# Reglas de privacidad

1. No se sube nombre, iniciales, RUT, número de ficha, teléfono, correo, dirección ni fecha exacta de un paciente. Tampoco en nombres de archivo ni en mensajes de commit.
2. Cada caso usa un código al azar. La tabla que une código y paciente vive solo en el almacenamiento que defina la clínica.
3. Las fechas se convierten en edad, año y semestre, o meses desde la presentación. La columna `entra_al_repositorio` de [datos/registro-variables.csv](datos/registro-variables.csv) indica qué hacer con cada variable.
4. Quitar el nombre no basta. Un tumor raro, una edad extrema o una variante germinal pueden identificar a alguien. Una persona del comité revisa cada caso antes de subirlo.
5. Los datos de un paciente no se pegan en issues, comentarios ni solicitudes de cambio.
6. Un repositorio privado no equivale a un almacenamiento clínico autorizado. Subir casos, aunque estén anonimizados, requiere el visto bueno del comité de ética y de la clínica.

## Revisión automática

`scripts/revisar_privacidad.py` busca RUT, campos de identificación llenos, tipos de archivo no permitidos y, dentro de `casos/`, fechas exactas. **No detecta nombres sueltos ni iniciales.** Ayuda a evitar descuidos, pero no reemplaza la revisión humana.

## Si se sube un dato por error

Borrar el archivo no basta, porque queda en el historial. Hay que avisar al responsable del comité, limpiar el historial y volver a revisar quién tuvo acceso.
