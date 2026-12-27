# Comité Molecular de Tumores

Repositorio privado del Comité Molecular de Tumores de Clínica Alemana de Santiago. Reúne en un solo lugar la normativa, las plantillas, los protocolos, el diccionario de datos y la literatura del comité.

**Aquí no entra ningún dato que identifique a un paciente.** Las reglas están en [PRIVACIDAD.md](PRIVACIDAD.md).

| Carpeta | Contenido | Estado |
|---|---|---|
| [normativa](normativa/README.md) | Normativa v1.1, borradores del SOP, manual de NGS, escala ESCAT | Copiado de Drive |
| [plantillas](plantillas/README.md) | Solicitud, guion de discusión e informe, en blanco | Listas para revisar |
| [agenda](agenda/README.md) | Reglas de agendamiento y plantilla de sesión | Listas para revisar |
| [datos](datos/registro.md) | Variables del registro y diccionario REDCap del levantamiento | Propuesta, falta fijar las letras A a D |
| [protocolos](protocolos/README.md) | Registro CMT, RetroCOM, ReCOM, comité frente a IA | RetroCOM aún no se ingresa a ética |
| [literatura](literatura/README.md) | Índice de artículos con DOI | 131 artículos; falta revisar biomarcador, sesión y conclusión |
| [manual-oncologia-molecular](manual-oncologia-molecular/README.md) | Apuntes, mapas conceptuales, reflexiones y análisis crítico de literatura | Plantillas listas, aún sin notas |
| [lineas-investigacion](lineas-investigacion/README.md) | Preguntas abiertas y su sustento | Primera lista |
| [casos](casos/README.md) | Casos anonimizados | Vacía hasta contar con autorización |

Las contradicciones entre documentos que el comité debe resolver están en [PENDIENTES.md](PENDIENTES.md).

## Drive y este repositorio

La [carpeta madre en Google Drive](https://drive.google.com/drive/folders/1E4LdFIc86aGVYxbv5kkwNRa6P7Rtztcw) reúne todo lo que el comité necesita para funcionar. Para que no haya dos versiones distintas:

| Material | Dónde está la versión que vale |
|---|---|
| Normativa, plantillas, agenda, variables e índice de literatura | Este repositorio. En Drive hay copias de lectura |
| Manual de oncología molecular | Este repositorio. En [Drive](https://drive.google.com/drive/folders/1nPAw6ltlxW_xk6EN3Y6DgOohE1Bpxvmo) hay borradores y material de apoyo |
| PDF de artículos y congresos | Drive |
| Protocolos en curso y calendario | Claude Docs. Drive y el repositorio los enlazan |
| Datos identificables | Ninguno de los tres |

## Fuera de este repositorio

- Compás, Navegación de Pacientes y Orquestador Oncológico, que son proyectos aparte.
- La base con datos identificables, los resúmenes de ficha, los informes moleculares y la tabla que une cada código con su paciente.
- Los PDF de artículos, por derechos de autor. Están en Drive y el índice los enlaza.

## Antes del primer commit

```
git config core.hooksPath .githooks
```

Eso activa una revisión que bloquea archivos con RUT, planillas, documentos de Office, PDF, imágenes y bases de datos.
