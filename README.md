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
| [literatura](literatura/README.md) | Índice de artículos con DOI | 105 artículos; falta revisar biomarcador, sesión y conclusión |
| [lineas-investigacion](lineas-investigacion/README.md) | Preguntas abiertas y su sustento | Primera lista |
| [casos](casos/README.md) | Casos anonimizados | Vacía hasta contar con autorización |

Las contradicciones entre documentos que el comité debe resolver están en [PENDIENTES.md](PENDIENTES.md).

## Fuera de este repositorio

- Compás, Navegación de Pacientes y Orquestador Oncológico, que son proyectos aparte.
- La base con datos identificables, los resúmenes de ficha, los informes moleculares y la tabla que une cada código con su paciente.
- Los PDF de artículos, por derechos de autor. Se registran por DOI.

## Antes del primer commit

```
git config core.hooksPath .githooks
```

Eso activa una revisión que bloquea archivos con RUT, planillas, documentos de Office, PDF, imágenes y bases de datos.
