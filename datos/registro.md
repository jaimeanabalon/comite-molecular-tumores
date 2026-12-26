# Datos del registro

- [registro-variables.csv](registro-variables.csv): variables del registro, tomadas de la sección 8 de ReCOM. La última columna, `entra_al_repositorio`, es una **propuesta de Claude** sobre cómo anonimizar cada una y necesita la aprobación del comité.
- [levantamiento-proceso-redcap.csv](levantamiento-proceso-redcap.csv): diccionario REDCap de 65 campos para describir cómo opera el comité. Mide el proceso y no incluye identificadores de pacientes.

Los formularios son cuatro: 1, presentación; 2, valoración del comité; 3, implementación; 4, seguimiento.

## Dominios de recomendación

| Dominio | Accionable si… |
|---|---|
| Tratamiento dirigido o inmunoterapia | Existe fármaco con biomarcador ESCAT I–III |
| Ensayo clínico | Se identifica un ensayo abierto concreto |
| Estudio diagnóstico adicional | Cambia potencialmente la conducta |
| Estudio germinal | Cumple criterios de seguimiento germinal |
| Seguimiento | Modifica el plan de controles |
| Cambio de diagnóstico | Siempre |
| Cambio de pronóstico | Se comunica al tratante o paciente |
| Sin cambio de conducta | No accionable |

La clasificación A a D no está definida aquí porque los protocolos se contradicen. Ver [PENDIENTES.md](../PENDIENTES.md).
