# PRO-CMT-01 — Procedimiento operativo del Comité de Oncología Molecular

## ESQUELETO DE CONTRASTE — v0.1

> **Este documento no es el SOP.** Es una referencia estructural construida a partir del corpus de consenso internacional (ESMO POWG 2025, IASLC 2025, CAN.HEAL 2025) y de las restricciones locales conocidas, para contrastarla contra la estructura que emerja del levantamiento de 10 sesiones. Todo valor numérico está marcado `[PROV]` y es provisional por definición: ninguno debe adoptarse sin dato propio.
>
> **Riesgo de uso:** un esqueleto razonable tiende a convertirse en documento final por inercia. Si al terminar el levantamiento la estructura resultante coincide en todo con esta, lo más probable no es que el esqueleto haya acertado, sino que el levantamiento se leyó a través de él.

---

## 0. Control documental

| Campo | Valor |
|---|---|
| Código | PRO-CMT-01 |
| Versión | 0.1 (esqueleto de contraste) |
| Documento superior | Normativa única de comités oncológicos — Anexo Comité de Oncología Molecular |
| Autor | Dr. Jaime Anabalón, coordinador del CMT |
| Aprueba | Unidad de Medicina de Precisión |
| Fecha de emisión | `[PROV]` |
| Fecha de próxima revisión | 12 meses desde la emisión |
| Distribución | Oncología Médica, Hemato-Oncología, Neuro-Oncología, Anatomía Patológica, Laboratorio Clínico, Oncogenética, Centro de Ensayos Clínicos |

---

## 1. Objetivo

Establecer el procedimiento mediante el cual el Comité de Oncología Molecular (CMT) recibe, prepara, discute, informa y da seguimiento a casos oncológicos cuya conducta terapéutica no está definida por las guías vigentes y requiere interpretación de información molecular.

## 2. Alcance

**Aplica a:** todo caso ingresado formalmente al CMT, con independencia del servicio de origen y de si el paciente es de atención institucional o derivado externo.

**No aplica a:** casos cuya conducta está establecida por guía clínica vigente y que corresponden al comité oncológico de órgano; solicitudes de interpretación puntual de un informe molecular sin decisión terapéutica asociada, que se resuelven por consulta directa a Anatomía Patológica.

**Naturaleza de la recomendación.** Las recomendaciones del CMT tienen carácter asesor. La decisión terapéutica y su ejecución son responsabilidad del médico tratante, quien conserva la facultad de apartarse de la recomendación dejando constancia en ficha. El CMT no prescribe, no gestiona autorizaciones y no reemplaza al comité oncológico correspondiente.

## 3. Definiciones y abreviaturas

`[PROV — completar]` CMT, ESCAT, OncoKB, HGVS, VUS, ctDNA, MRD, TMB, MSI/dMMR, ACMG, CEIC, TAT, caso índice, caso re-discutido, recomendación principal, hallazgo no solicitado.

## 4. Marco de referencia

**Normativo nacional:** Ley 20.120 (investigación en seres humanos), Ley 21.719 (protección de datos personales), Ley 20.850, resoluciones del CEIC institucional.
**Institucional:** Normativa única de comités oncológicos; política de consentimiento informado; política de gestión documental.
**Técnico:** ESCAT (ESMO), OncoKB, nomenclatura HGVS, criterios AMP/ASCO/CAP, guías ESMO/NCCN/ASCO, RECIST 1.1 e iRECIST, RANO, Choi y Lugano según entidad.

---

## 5. Composición, quórum y conflicto de interés

### 5.1 Núcleo indispensable
Una sesión válida requiere la presencia simultánea de, al menos:

1. Un oncólogo médico con formación en interpretación genómica.
2. Un patólogo o biólogo molecular con competencia en anotación de variantes.
3. El médico tratante del caso o un par designado por él.

### 5.2 Composición ampliada
Genética clínica / oncogenética, bioinformática, químico farmacéutico, hemato-oncología, neuro-oncología, radiología, cirugía, radioterapia, fellows, coordinación.

### 5.3 Quórum
`[PROV]` Se considera constituida la sesión con el núcleo indispensable presente. Sin él, los casos se difieren; **no se emite recomendación en ausencia de quórum.**

### 5.4 Conflicto de interés
Todo integrante declara conflictos de interés al incorporarse y los actualiza anualmente. Ante conflicto sobre un caso específico, el integrante lo declara al inicio de la discusión y se abstiene de la recomendación, con constancia en acta.

---

## 6. Descripción del procedimiento

> Estructura de nueve fases. **La cantidad y los cortes entre fases son hipótesis a contrastar**, no una decisión tomada.

### F1 — Solicitud e ingreso

| | |
|---|---|
| **Entrada** | Solicitud del médico tratante o de otro comité |
| **Responsable** | Médico solicitante / coordinación del CMT |
| **Salida** | Caso registrado con formulario de información mínima completo |
| **Plazo** | `[PROV]` acuse de recepción ≤2 días hábiles |

1. La solicitud se cursa exclusivamente por el formulario estructurado de información mínima. No se aceptan solicitudes verbales ni por mensajería.
2. El formulario incluye, como mínimo: identificación, diagnóstico con estadificación, histología, líneas previas y respuesta, estado funcional, estudio molecular disponible, comorbilidades relevantes, previsión y **pregunta concreta con propuesta explícita del tratante**.
3. Una solicitud sin pregunta concreta se devuelve; no se agenda.
4. Coordinación registra el ingreso, asigna correlativo y acusa recibo.

**Criterio de cumplimiento:** `[PROV]` ≥90% de los casos ingresan por formulario completo.

---

### F2 — Triage y elegibilidad

| | |
|---|---|
| **Entrada** | Caso registrado |
| **Responsable** | Coordinador del CMT |
| **Salida** | Decisión de triage documentada, incluidos rechazos y diferimientos |
| **Plazo** | `[PROV]` ≤3 días hábiles desde el ingreso |

1. **Indicaciones de discusión** (al menos una): progresión tras terapia estándar o ausencia de estándar; alteración potencialmente accionable no cubierta por guía; discordancia entre histología y perfil molecular; biología tumoral rara o compleja; evaluación de uso off-label; sospecha de predisposición hereditaria; interpretación de VUS con implicancia terapéutica; evaluación de elegibilidad a ensayo clínico.
2. **Condiciones clínicas** `[PROV]`: estado funcional compatible con tratamiento activo y expectativa de vida que permita ejecutar la recomendación. La aplicación de un umbral fijo (p. ej. ECOG ≤2, expectativa ≥12 semanas) queda supeditada al levantamiento: si se adopta, obliga a registrar los excluidos.
3. **Todo caso rechazado o diferido se registra** con su causa. Este registro constituye el denominador del indicador de cobertura y no es opcional.
4. Los casos diferidos por información faltante se devuelven al solicitante con la lista específica de lo que falta.

**Criterio de cumplimiento:** 100% de decisiones de triage registradas, incluidas las negativas.

---

### F3 — Verificación regulatoria y consentimiento

| | |
|---|---|
| **Entrada** | Caso aceptado en triage |
| **Responsable** | Coordinación con apoyo de oncogenética |
| **Salida** | Caso habilitado o bloqueado con causa |
| **Plazo** | Previo a la asignación de preparación |

1. Verificar existencia y disponibilidad del consentimiento para estudio molecular.
2. Verificar autorización anticipada para uso secundario de datos con fines de registro, docencia e investigación (Ley 21.719). En su ausencia, el caso se discute pero **no ingresa al registro prospectivo**.
3. Verificar aplicabilidad de aprobación CEIC vigente cuando el caso alimente el registro prospectivo.
4. Un caso no puede avanzar a F5 con estatus regulatorio "no verificado".

**Criterio de cumplimiento:** 0% de casos discutidos con estatus regulatorio no verificado.

---

### F4 — Verificación de material y estrategia diagnóstica

| | |
|---|---|
| **Entrada** | Caso habilitado |
| **Responsable** | Anatomía Patológica / Laboratorio Clínico *(interfaz externa al CMT)* |
| **Salida** | Informe molecular disponible o plan de obtención de material |
| **Plazo** | `[PROV]` — **no comprometible sin acuerdo escrito con Patología** |

1. Confirmar existencia, ubicación, antigüedad y suficiencia del material tumoral.
2. Si no hay estudio disponible: definir panel mínimo según histología, decidir entre tejido y biopsia líquida, y estimar plazo antes de agendar.
3. El informe molecular debe consignar nomenclatura HGVS, VAF y cobertura. Un informe que no las consigne se devuelve al laboratorio antes de la discusión.
4. **Interfaz declarada:** los plazos de esta fase dependen de un servicio externo al CMT. Se documentan como observados, no como comprometidos, mientras no exista acuerdo de nivel de servicio firmado.

---

### F5 — Preparación y curaduría

| | |
|---|---|
| **Entrada** | Informe molecular disponible |
| **Responsable** | Experto de entidad designado (oncólogo core o fellow supervisado) |
| **Salida** | Ficha de preparación estructurada, cargada al sistema antes de la sesión |
| **Plazo** | `[PROV]` asignación ≥4 días hábiles antes de la sesión; ficha cerrada ≥24 h antes |

1. Coordinación asigna el caso a un experto de la entidad correspondiente.
2. El experto anota cada alteración con: consecuencia a nivel de proteína en HGVS, clasificación de patogenicidad, **nivel ESCAT** y **nivel OncoKB**.
3. **Las VUS se consignan explícitamente**, con la razón por la que no se consideran accionables. No se omiten del análisis ni del informe.
4. Toda alteración con posible origen germinal se marca para derivación en F7. Solo variantes ACMG clase 4 y 5 se consignan en el informe final.
5. Búsqueda en fuentes definidas: OncoKB, CIViC, ClinVar, COSMIC, cBioPortal, PubMed, ClinicalTrials.gov y registro nacional de ensayos.
6. **Cruce contra los ensayos abiertos en la institución y en la red**, con resultado registrado aunque sea negativo.
7. La ficha de preparación se llena con campos cerrados. El texto libre se limita a un campo declarado no consultable.
8. **Registro de esfuerzo:** el preparador consigna horas dedicadas y número de publicaciones revisadas. Este dato alimenta el costeo del procedimiento y la sección 10.

**Criterio de cumplimiento:** `[PROV]` ≥80% de los casos con anotación ESCAT/OncoKB completa antes de la sesión.

---

### F6 — Sesión de comité

| | |
|---|---|
| **Entrada** | Fichas de preparación cerradas |
| **Responsable** | Coordinador del CMT |
| **Salida** | Acta con decisión por caso |
| **Plazo** | `[PROV]` cadencia y duración a definir con el dato de carga real |

1. Verificación de quórum al inicio; constancia en acta.
2. Declaración de conflictos de interés relativos a los casos de la tabla.
3. Presentación por el experto asignado: caso clínico, hallazgos moleculares anotados, opciones ordenadas por evidencia, vías de acceso.
4. Discusión y cierre en una de cuatro modalidades: consenso; consenso con disenso registrado; sin acuerdo con diferimiento y tarea específica; caso no alcanzado.
5. **Tiempo por caso** `[PROV]`: el valor se fija con la mediana observada en el levantamiento. No se agenda un número de casos superior al que la duración de la sesión permita discutir con preparación.
6. Los casos re-discutidos se identifican como tales y no cuentan como casos nuevos en los indicadores de volumen.

---

### F7 — Recomendación, priorización y vía de acceso

| | |
|---|---|
| **Entrada** | Decisión de la sesión |
| **Responsable** | Experto asignado y coordinador |
| **Salida** | Set de recomendaciones jerarquizadas con vía de acceso asignada |

1. Las recomendaciones se ordenan por nivel de evidencia, declarando la escala usada (ESCAT como primaria, OncoKB como complementaria).
2. **Cada recomendación lleva vía de acceso asignada** según semáforo: canasta institucional; cobertura FONASA; cobertura ISAPRE con copago; Ley 20.850; uso compasivo o programa de acceso ampliado; ensayo clínico; pago de bolsillo; sin vía identificada.
3. Una recomendación sin vía de acceso identificada se emite igualmente, marcada como tal. **No se omite, y tampoco se presenta como equivalente a una accesible.**
4. Toda sospecha de predisposición hereditaria genera derivación formal a oncogenética, registrada como recomendación independiente.
5. Los hallazgos no solicitados se manejan según el Anexo E. La política de recontacto se aplica con independencia de que el hallazgo sea o no accionable.

---

### F8 — Informe y comunicación

| | |
|---|---|
| **Entrada** | Recomendaciones jerarquizadas |
| **Responsable** | Experto asignado; visa del coordinador |
| **Salida** | Informe cargado en ficha clínica |
| **Plazo** | `[PROV]` ≤5 días hábiles desde la sesión |

1. El informe es breve. El detalle técnico permanece en el informe molecular del laboratorio, que se referencia sin transcribirse.
2. Contenido mínimo: datos clinicopatológicos; hallazgos de biomarcadores con detalle de la muestra; recomendaciones jerarquizadas por nivel de evidencia, incluidas las que requieren derivación externa; manejo de hallazgos germinales; recomendaciones de estudio adicional; vía de acceso por recomendación; asistentes y fecha; identificación del responsable.
3. Nomenclatura HGVS obligatoria para toda variante mencionada.
4. Carga en ficha clínica electrónica y notificación al tratante. El archivo local del comité no sustituye la carga en ficha.
5. Constancia explícita del carácter asesor de la recomendación.

---

### F9 — Cierre de ciclo y seguimiento

| | |
|---|---|
| **Entrada** | Informe emitido |
| **Responsable** | Coordinación de registro |
| **Salida** | Registro de implementación y desenlace |
| **Plazo** | `[PROV]` corte a 30, 90 y 180 días |

1. Se verifica si la recomendación principal fue implementada, con categorías: implementada; implementada parcialmente; no implementada; desconocido.
2. Ante no implementación se registra la causa con taxonomía cerrada: razón médica; fallecimiento; falta de acceso o financiamiento; decisión del paciente; pérdida de seguimiento; cambio de conducta del tratante.
3. Se registra desenlace según criterio aplicable a la entidad (RECIST 1.1, iRECIST, RANO, Choi o Lugano) y estado vital.
4. Los casos con recomendación de ensayo clínico se siguen hasta screening, con resultado registrado.
5. **Esta fase es la que convierte el registro en cohorte prospectiva.** Sin ella, el componente de investigación del programa carece de sustrato y los indicadores de resultado no son calculables.

---

## 7. Registros generados

| Registro | Fase | Soporte | Retención |
|---|---|---|---|
| Formulario de información mínima | F1 | REDCap | `[PROV]` |
| Bitácora de triage, incluidos rechazos | F2 | REDCap | `[PROV]` |
| Verificación regulatoria | F3 | REDCap | `[PROV]` |
| Ficha de preparación y curaduría | F5 | REDCap | `[PROV]` |
| Acta de sesión | F6 | Gestión documental institucional | `[PROV]` |
| Informe del comité | F8 | Ficha clínica electrónica | Según norma institucional |
| Seguimiento e implementación | F9 | REDCap | `[PROV]` |

Principio transversal: **si un campo admite texto libre, no es consultable.** Todo dato destinado a análisis se captura con vocabulario controlado.

---

## 8. Indicadores

Tres capas separadas. La confusión entre la capa 2 y la capa 3 es el error de medición más frecuente en este tipo de programas y debe evitarse explícitamente en toda comunicación institucional.

### Capa 1 — Proceso (controlables por el CMT)
| Indicador | Meta |
|---|---|
| Casos ingresados por formulario completo | `[PROV]` |
| Días solicitud → decisión de triage | `[PROV]` |
| Casos con anotación ESCAT/OncoKB previa a la sesión | `[PROV]` |
| Días sesión → informe emitido | `[PROV]` |
| Decisiones de triage registradas, incluidas negativas | 100% |

### Capa 2 — Resultado del comité (controlables, no clínicos)
| Indicador | Meta |
|---|---|
| Casos con recomendación accionable | `[PROV]` — línea base del piloto: 61% |
| Casos con evaluación de elegibilidad a ensayo registrada | `[PROV]` |
| Recomendaciones con vía de acceso identificada | `[PROV]` |
| Cobertura: elegibles que efectivamente llegan | No medible hasta que exista denominador (F2.3) |

### Capa 3 — Resultado clínico (parcialmente fuera de control del CMT)
| Indicador | Referencia externa |
|---|---|
| Recomendaciones implementadas | 20,8% en metaanálisis de 34 estudios; 28,8–31,7% en serie de Freiburg |
| Pacientes ingresados a ensayo desde recomendación del CMT | `[PROV]` |
| Desenlace de los pacientes con terapia dirigida por CMT | `[PROV]` |

> **Advertencia de uso.** La tasa de recomendación (capa 2) y la tasa de implementación (capa 3) no son el mismo indicador y difieren en un factor de dos a tres en toda la literatura disponible. El 61% del piloto pertenece a la capa 2. Presentarlo como resultado del programa compromete al comité con una cifra que ningún centro publicado alcanza en la capa 3.

### Indicadores dependientes de terceros
Días entre resultado molecular disponible y discusión (depende de Anatomía Patológica) y plazo de firma de contrato de estudio (depende de Fiscalía y Centro de Ensayos) se **monitorean y reportan, pero no se comprometen** como meta del CMT mientras no exista acuerdo escrito con esas áreas.

---

## 9. Desviaciones y gestión de riesgos

1. Toda desviación al procedimiento se registra con causa y se revisa en la reunión de gestión del comité.
2. Riesgos identificados y su control:

| Riesgo | Control previsto |
|---|---|
| Volumen que excede la capacidad de preparación | Tope de casos por sesión derivado de la sección 10; lista de espera visible |
| Concentración de la preparación en una sola persona | Rotación documentada de expertos de entidad; fellows supervisados |
| Recomendación sin vía de acceso presentada como opción efectiva | Semáforo obligatorio en F7 y en el informe |
| Registro sin autorización de uso secundario | Bloqueo en F3 |
| Pérdida de seguimiento | Cortes programados en F9 con responsable nominado |

---

## 10. Recursos requeridos por fase

> Sección sin equivalente en las guías internacionales, e imprescindible aquí. Se completa con los datos de horas del levantamiento. Su función es que el procedimiento explicite lo que cuesta ejecutarlo, en lugar de dejarlo implícito en la disponibilidad voluntaria del equipo.

| Fase | Rol | Horas por caso | Horas por sesión `[PROV]` |
|---|---|---|---|
| F1–F2 | Coordinación | `[PROV]` | |
| F3 | Coordinación / oncogenética | `[PROV]` | |
| F5 | Experto de entidad | `[PROV]` | |
| F6 | Todos los asistentes | `[PROV]` | |
| F7–F8 | Experto y coordinador | `[PROV]` | |
| F9 | Coordinación de registro | `[PROV]` | |
| **Total** | | | |

**Condición de cumplimiento del procedimiento.** Los criterios y plazos comprometidos en las fases F5, F8 y F9 son alcanzables con la dotación consignada en esta tabla. Un aumento del volumen de casos por sesión sin aumento proporcional de estos recursos no permite sostener dichos criterios.

---

## 11. Anexos

| Código | Contenido | Versionado |
|---|---|---|
| A | Formulario de información mínima | Independiente |
| B | Ficha de preparación y curaduría | Independiente |
| C | Plantilla de informe del comité | Independiente |
| D | Matriz de accionabilidad y vías de acceso (semáforo) | Independiente |
| E | Política de hallazgos no solicitados y de recontacto | Independiente |
| F | Consentimiento con autorización anticipada para uso secundario | Según CEIC |
| G | Acta tipo de sesión | Independiente |

---

## 12. Control de cambios

| Versión | Fecha | Autor | Cambio |
|---|---|---|---|
| 0.1 | `[PROV]` | J. Anabalón | Esqueleto de contraste previo al levantamiento |

---

## Apéndice — Cómo usar este esqueleto contra el levantamiento

Al completar los 10 registros, contrastar cada fase con tres preguntas:

1. **¿Existe la fase en la práctica actual?** Si no existe en ningún caso, no puede escribirse como estándar vigente: va como objetivo con fecha. F3 y F9 son las candidatas más probables.
2. **¿Los cortes entre fases coinciden con los cambios de responsable?** Si dos fases consecutivas siempre tienen el mismo responsable y ocurren en el mismo acto, se fusionan. Si una fase cambia de responsable a la mitad, se parte.
3. **¿El valor `[PROV]` sobrevive al dato?** Si el plazo observado es el doble del provisional, el que cambia es el del SOP, no el dato. Un procedimiento que fija plazos que el equipo no cumple deja de ser leído a los tres meses.

Y una cuarta, que se responde una sola vez al final: **¿cuántas fases quedaron?** Si el resultado es distinto de nueve, el esqueleto cumplió su función. Si es exactamente nueve, conviene revisar si el levantamiento se interpretó con este documento a la vista.

---

## Referencias

- Aftimos P, et al. ESMO Precision Oncology Working Group recommendations on the structure and quality indicators for molecular tumour boards in clinical practice. *Ann Oncol*. 2025. https://doi.org/10.1016/j.annonc.2025.02.009
- Aldea M, et al. Molecular Tumor Boards: A consensus statement from the IASLC. *J Thorac Oncol*. 2025. https://doi.org/10.1016/j.jtho.2025.07.009
- Ciliberto G, et al. A decalogue of Molecular Tumor Board (MTB) recommendations from the CAN.HEAL Consortium. *Eur J Cancer*. 2025;222:115433. https://doi.org/10.1016/j.ejca.2025.115433
- Gladstone B, et al. Systematic review and meta-analysis of molecular tumor board data on clinical effectiveness and evaluation gaps. *NPJ Precis Oncol*. 2025;9. https://doi.org/10.1038/s41698-025-00865-1
- Hoefflin R, et al. Transitioning the Molecular Tumor Board from Proof of Concept to Clinical Routine. *Cancers*. 2021;13. https://doi.org/10.3390/cancers13051151
- Jain NM, et al. Framework for Implementing and Tracking A Molecular Tumor Board at an NCI-Designated Comprehensive Cancer Center. *The Oncologist*. 2021. https://doi.org/10.1002/onco.13936
- Mock A, et al. NCT/DKFZ MASTER handbook of interpreting whole-genome, transcriptome, and methylome data for precision oncology. *NPJ Precis Oncol*. 2023;7. https://doi.org/10.1038/s41698-023-00458-w
- Van der Velden DL, et al. Molecular Tumor Boards: current practice and future needs. *Ann Oncol*. 2017;28:3070–3075. https://doi.org/10.1093/annonc/mdx528
