Versión 1.0 · Estudio retrospectivo observacional · 50 pacientes

Título propuesto (inglés)

Beyond Concordance: Generative Artificial Intelligence Versus Molecular Tumor Board Recommendations and Real-World Treatment Gaps in Precision Oncology.

Título en español

Más allá de la concordancia: comparación entre inteligencia artificial generativa y un comité oncológico molecular, e identificación de brechas terapéuticas en la práctica clínica.

# 1. Resumen del protocolo

Se propone un estudio observacional, retrospectivo, unicéntrico, de 50 pacientes consecutivos previamente evaluados por un Comité Oncológico Molecular (MTB).

Se reconstruirá la información clínica y molecular disponible al momento de cada comité. Esta información será entregada, de manera estandarizada y desidentificada, a un modelo de lenguaje generativo (LLM), sin revelar las recomendaciones originales del MTB ni los tratamientos recibidos posteriormente.

Se compararán las recomendaciones del MTB y del LLM en términos de concordancia, pertinencia clínica, nivel de evidencia y oportunidades terapéuticas adicionales. Posteriormente se evaluará la implementación de las recomendaciones y las barreras que condicionaron el tratamiento efectivamente recibido.

Objetivo principal: determinar la concordancia entre las recomendaciones terapéuticas del LLM y las del MTB.

Objetivos secundarios prioritarios: evaluar la calidad clínica de las recomendaciones, identificar oportunidades terapéuticas y de investigación no consideradas por cada estrategia y caracterizar las brechas entre recomendaciones y tratamientos administrados.

El estudio tendrá carácter exploratorio y generador de hipótesis, sin intervención sobre las decisiones asistenciales.

# 2. Justificación científica

Los comités oncológicos moleculares integran datos clínicos, anatomopatológicos, genómicos y terapéuticos para formular recomendaciones individualizadas. Su funcionamiento requiere interpretación de biomarcadores, revisión continua de evidencia y conocimiento de alternativas de tratamiento y ensayos clínicos.

Los LLM podrían facilitar la síntesis de información y la identificación de opciones terapéuticas. Sin embargo, pueden generar recomendaciones no sustentadas, referencias inexistentes o sugerencias que no consideran adecuadamente el contexto clínico.

La comparación de ambos sistemas no debe asumir que el MTB constituye un patrón de referencia infalible. Por este motivo, se propone una adjudicación independiente de la calidad de las recomendaciones.

El componente diferencial del presente estudio será evaluar no solamente la concordancia, sino también la distancia entre las opciones terapéuticas identificadas y su implementación real, particularmente en un sistema sanitario donde la disponibilidad y el financiamiento pueden limitar el acceso a medicina de precisión.

# 3. Diseño y población

| Elemento              | Definición                                                     |
|-----------------------|----------------------------------------------------------------|
| Tipo                  | Observacional, retrospectivo, analítico y exploratorio         |
| Centro                | Unicéntrico                                                    |
| Muestra               | 50 pacientes                                                   |
| Muestreo              | Consecutivo, no probabilístico                                 |
| Unidad primaria       | Paciente/caso discutido                                        |
| Comparadores          | MTB versus un LLM preespecificado                              |
| Referencia de calidad | Panel de expertos independiente                                |
| Seguimiento           | Desde la discusión del MTB hasta el último registro disponible |
| Intervención          | Ninguna                                                        |

## Criterios de inclusión

1.  Pacientes adultos con tumores sólidos presentados en el MTB durante el período definido.

2.  Disponibilidad de un informe o acta con la recomendación original.

3.  Disponibilidad de información clínica y molecular suficiente para reconstruir el caso.

4.  Registro de la fecha de discusión del MTB.

## Criterios de exclusión

5.  Información insuficiente para interpretar el contexto clínico o molecular.

6.  Ausencia de documentación que permita identificar las recomendaciones del comité.

7.  Casos duplicados: se considerará únicamente la primera discusión elegible por paciente.

Los casos sin seguimiento posterior suficiente no deberían excluirse automáticamente: pueden incluirse en el análisis de concordancia y clasificarse como no evaluables para determinados desenlaces de implementación.

# 4. Reconstrucción retrospectiva de los casos

Se establecerá una fecha índice, correspondiente al día de discusión del MTB.

La información destinada al LLM incluirá exclusivamente datos disponibles en esa fecha.

| Dominio       | Variables                                                                     |
|---------------|-------------------------------------------------------------------------------|
| Demográfico   | Edad al comité, sexo                                                          |
| Oncológico    | Tumor primario, histología, estadio, extensión de enfermedad                  |
| Clínico       | ECOG, comorbilidades relevantes, función orgánica si afecta elegibilidad      |
| Terapéutico   | Líneas previas, fármacos, respuesta y motivo de suspensión                    |
| Molecular     | Plataforma de NGS, genes evaluados, variantes, VAF, amplificaciones, fusiones |
| Biomarcadores | MSI/MMR, TMB, HER2, PD-L1 y otros según tumor                                 |
| Contexto      | Motivo de presentación al MTB y pregunta clínica específica                   |

Los resultados negativos relevantes también deben incluirse, para evitar que el modelo suponga ausencia de alteraciones no documentadas.

Control temporal: en el análisis principal se exigirá que la justificación de las recomendaciones se base en evidencia disponible a la fecha índice. Si el LLM dispone de conocimiento posterior, sus recomendaciones deberán ser verificadas retrospectivamente y las que dependan de evidencia futura se clasificarán por separado.

# 5. Evaluación mediante inteligencia artificial

## 5.1. Selección del modelo

Se utilizará un LLM preespecificado, registrando nombre comercial, versión exacta, fecha de acceso, configuración y capacidades de búsqueda bibliográfica.

Recomendaría utilizar un solo modelo en el análisis principal, para evitar dispersar una muestra relativamente pequeña entre múltiples comparaciones.

La elección debe realizarse antes de procesar los casos. No se seleccionará retrospectivamente el modelo que produzca mejores resultados.

## 5.2. Procedimiento

Cada caso se presentará al LLM en una sesión independiente, mediante un prompt estandarizado.

El modelo no tendrá acceso a las recomendaciones del MTB, al tratamiento posterior ni a los resultados clínicos subsecuentes.

Se solicitará:

- Identificación e interpretación de alteraciones moleculares accionables.

- Recomendación terapéutica principal y alternativas razonables.

- Nivel de evidencia según ESCAT, cuando corresponda.

- Biomarcadores o pruebas complementarias recomendadas.

- Ensayos clínicos potencialmente pertinentes.

- Justificación científica con referencias verificables.

- Limitaciones, incertidumbre y datos clínicos faltantes.

## 5.3. Prompt estandarizado

You are an expert multidisciplinary molecular tumor board specializing in precision oncology.

You will receive a de-identified clinical case, including cancer diagnosis, stage, previous treatments, relevant clinical characteristics, and molecular profiling results.

Your task is to independently evaluate the case and provide evidence-based recommendations.

Instructions:

8.  Identify clinically relevant molecular alterations and explain their potential actionability.

9.  Recommend the most appropriate therapeutic strategy, considering the patient's clinical context and previous treatments.

10. Provide reasonable alternative treatments, clearly distinguishing approved therapies, off-label options, and investigational treatments.

11. Assign an ESCAT evidence tier to relevant molecular targets when applicable.

12. Identify additional molecular tests or biomarkers that could meaningfully influence management.

13. Identify potentially relevant clinical trials, distinguishing molecular matching from confirmed eligibility.

14. Support your recommendations with verifiable scientific evidence, including references.

15. Explicitly identify uncertainty, contraindications, and missing information.

16. Do not invent clinical trial identifiers, references, treatment approvals, or evidence.

17. Base your assessment exclusively on information and scientific evidence available on or before \[INDEX DATE\]. Do not use subsequent evidence.

Output format:

A. Clinical and molecular interpretation

B. Primary therapeutic recommendation

C. Alternative therapeutic recommendations

D. Evidence level and rationale

E. Additional testing recommendations

F. Potential clinical trials

G. Limitations and uncertainties

Clinical case:

\[STANDARDIZED PATIENT DATA\]

El prompt exige un corte temporal, pero esta instrucción por sí sola no garantiza que el LLM ignore información posterior. Por ello, las referencias y recomendaciones deberán verificarse con publicaciones, registros y aprobaciones vigentes a la fecha índice.

Si se dispone de infraestructura, sería preferible utilizar un entorno con acceso restringido a una biblioteca documental fechada. De lo contrario, se documentará explícitamente el riesgo de contaminación temporal.

## 5.4. Reproducibilidad

Cada caso será evaluado dos veces por el mismo modelo, en sesiones independientes y con parámetros equivalentes.

La primera respuesta predefinida se utilizará para el análisis principal. La segunda permitirá evaluar variabilidad de las recomendaciones.

No se permitirá modificar el prompt individualmente para mejorar el resultado de un caso.

# 6. Evaluación de concordancia

Este es uno de los puntos que conviene definir con mayor precisión.

La concordancia se medirá a nivel de paciente, comparando la estrategia terapéutica prioritaria del MTB con la del LLM.

## Clasificación propuesta

| Categoría             | Definición                                                                                                                                                   |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Concordancia completa | Misma estrategia terapéutica principal o clínicamente equivalente, para el mismo momento de tratamiento.                                                     |
| Concordancia parcial  | El tratamiento principal de una estrategia aparece como alternativa razonable en la otra, o existe coincidencia de clase sin equivalencia terapéutica plena. |
| Discordancia          | Recomendaciones terapéuticas diferentes, no equivalentes o incompatibles.                                                                                    |
| No evaluable          | Información insuficiente o recomendación que no permite establecer una comparación válida.                                                                   |

El endpoint primario será la proporción de casos con concordancia completa.

Como análisis secundario, se calculará la concordancia ampliada, incluyendo las categorías completa y parcial.

Cuando el MTB recomiende varias opciones sin jerarquizarlas, se aplicará una regla de codificación predefinida. No se seleccionará a posteriori la alternativa que maximice la concordancia con el LLM.

# 7. Evaluación independiente de la calidad

Propongo un panel de dos oncólogos con experiencia en medicina de precisión, que no hayan participado en las decisiones originales del MTB. Un tercer experto resolverá las discrepancias.

Los evaluadores recibirán las recomendaciones del MTB y del LLM en formato homogéneo, sin identificar su procedencia, cuando sea posible. Se anonimizará también el estilo de redacción para reducir el riesgo de reconocer respuestas generadas por IA.

Cada recomendación será evaluada según cuatro dimensiones.

| Dimensión           | Evaluación                                                                               |
|---------------------|------------------------------------------------------------------------------------------|
| Pertinencia clínica | Apropiada, potencialmente apropiada, inapropiada o no evaluable                          |
| Evidencia           | ESCAT y concordancia con guías/evidencia a la fecha índice                               |
| Seguridad           | Presencia de contraindicación, riesgo clínico o recomendación potencialmente perjudicial |
| Factibilidad        | Disponible localmente, acceso condicionado, no disponible o indeterminado                |

La factibilidad no modificará la calificación de validez científica: una terapia inaccesible puede seguir siendo una recomendación clínicamente apropiada.

Para cada alternativa adicional identificada exclusivamente por el LLM, se evaluará si representa una oportunidad terapéutica válida no mencionada por el MTB.

Se realizará el análisis inverso para identificar oportunidades omitidas por el LLM.

También se registrarán errores de interpretación molecular, referencias inexistentes y afirmaciones no respaldadas.

# 8. Brecha entre recomendación y tratamiento recibido

Esta evaluación se realizará en una segunda etapa, después de completar la comparación ciega de recomendaciones.

Se revisará la ficha clínica desde la fecha índice hasta el último seguimiento disponible.

Para cada paciente se registrará:

- Tratamiento sistémico recibido después del MTB, con fechas de inicio.

- Correspondencia con las recomendaciones del comité.

- Correspondencia con las recomendaciones del LLM.

- Acceso a tratamientos dirigidos o inmunoterapia.

- Inclusión efectiva en ensayos clínicos.

- Motivos documentados de no implementación.

Las barreras se clasificarán como económicas, administrativas, de disponibilidad, clínicas, relacionadas con preferencias del paciente u otras.

Es importante distinguir entre pacientes que no recibieron la recomendación por una barrera de acceso y aquellos que no la recibieron por razones clínicas justificadas.

## Análisis de oportunidades perdidas

Para cada recomendación adicional del LLM considerada apropiada, se determinará retrospectivamente:

18. Si estaba sustentada por evidencia existente a la fecha del MTB.

19. Si el paciente cumplía los criterios clínicos conocidos para recibirla.

20. Si el tratamiento o ensayo estaba realmente disponible o era accesible.

21. Si su omisión podría representar una oportunidad terapéutica no identificada.

No se asumirá que una oportunidad identificada habría producido mejores resultados clínicos.

# 9. Objetivos y desenlaces definitivos

| Tipo         | Desenlace                                       | Medida                              |
|--------------|-------------------------------------------------|-------------------------------------|
| Primario     | Concordancia completa MTB–LLM                   | n/N, porcentaje e IC 95%            |
| Secundario   | Concordancia completa o parcial                 | n/N e IC 95%                        |
| Secundario   | Recomendaciones clínicamente apropiadas         | Proporción por origen               |
| Secundario   | Oportunidades adicionales válidas del LLM       | Pacientes con ≥1 oportunidad        |
| Secundario   | Oportunidades omitidas por el LLM               | Pacientes con ≥1 oportunidad        |
| Secundario   | Errores o alucinaciones                         | Número y proporción                 |
| Secundario   | Reproducibilidad del LLM                        | Concordancia entre ejecuciones      |
| Secundario   | Implementación de recomendaciones MTB           | Proporción de pacientes             |
| Exploratorio | Implementación de opciones coincidentes con LLM | Proporción de pacientes             |
| Exploratorio | Barreras de acceso                              | Frecuencia por categoría            |
| Exploratorio | Ensayos clínicos potenciales                    | Oportunidades válidas identificadas |

Para el análisis de recomendaciones individuales, se distinguirán las unidades de análisis paciente y recomendación. Los intervalos de confianza y las comparaciones deberán considerar que varias recomendaciones pueden pertenecer al mismo paciente.

# 10. Plan estadístico

La muestra estará constituida por 50 casos, seleccionados consecutivamente en un período predefinido.

Las variables categóricas se presentarán mediante frecuencias absolutas y relativas, con intervalos de confianza del 95% para las proporciones principales.

Las variables continuas se resumirán mediante mediana y rango intercuartílico, o media y desviación estándar según su distribución.

La concordancia completa se estimará como proporción de casos concordantes sobre el total evaluable, utilizando intervalos de confianza de Wilson.

Para las categorías completa, parcial y discordante se describirá la distribución y, si corresponde, se calculará un coeficiente de concordancia apropiado.

Se evaluará la reproducibilidad del LLM comparando las dos ejecuciones por paciente.

Los análisis por tipo de tumor, nivel ESCAT, línea de tratamiento y disponibilidad terapéutica serán exploratorios.

Dado el tamaño muestral, no se plantearán análisis confirmatorios de superioridad ni modelos multivariables extensos.

No se imputarán recomendaciones faltantes. Se informarán los denominadores de cada análisis y las razones de no evaluabilidad.

# 11. Consideraciones éticas

El protocolo será sometido a evaluación por un Comité Ético-Científico, incluyendo una solicitud de dispensa de consentimiento informado si corresponde, considerando su naturaleza retrospectiva y ausencia de intervención.

Los datos serán codificados antes de su procesamiento por el LLM. La llave de reidentificación permanecerá bajo custodia institucional.

No se ingresarán nombres, RUT, fechas de nacimiento completas, números de ficha ni otros identificadores directos en plataformas externas.

El procesamiento se realizará únicamente en un entorno autorizado por la institución, conforme a las normas de confidencialidad, protección de datos personales y uso secundario de información clínica aplicables en Chile.

Las recomendaciones del LLM no modificarán retrospectivamente ni influirán en las decisiones asistenciales.

# 12. Limitaciones anticipadas

Las principales limitaciones serán el tamaño muestral reducido, la naturaleza unicéntrica del estudio, la heterogeneidad de diagnósticos y la posible ausencia de documentación sobre las razones de algunas decisiones.

Una limitación particularmente importante será el sesgo retrospectivo por disponibilidad de conocimiento posterior. Aunque el prompt indique una fecha límite, un modelo actual puede conocer tratamientos y estudios publicados después de la discusión original.

También existirá riesgo de sesgo en la adjudicación, dado que los evaluadores podrían reconocer recomendaciones procedentes del LLM.

Finalmente, la concordancia con el MTB no permitirá establecer por sí sola superioridad clínica, y la identificación de oportunidades no permitirá inferir beneficios en supervivencia o calidad de vida.

# 13. Planilla de recolección de datos

Prepararía una base estructurada con cinco módulos:

| Módulo              | Contenido                                                                              |
|---------------------|----------------------------------------------------------------------------------------|
| A. Paciente         | Identificador, fecha índice, diagnóstico, estadio, ECOG, líneas previas                |
| B. Perfil molecular | Plataforma, alteraciones, biomarcadores, ESCAT                                         |
| C. Recomendaciones  | MTB, LLM ejecución 1, LLM ejecución 2                                                  |
| D. Adjudicación     | Concordancia, calidad, evidencia, seguridad, oportunidades                             |
| E. Seguimiento      | Tratamiento recibido, fecha de inicio, ensayos, barreras y motivo de no implementación |

Mantendría los datos clínicos y las recomendaciones originales en tablas separadas, vinculadas por un identificador codificado, para preservar el cegamiento durante la evaluación del LLM.

# 14. Cronograma estimado

| Período       | Actividad                                                |
|---------------|----------------------------------------------------------|
| Semanas 1–2   | Aprobaciones, selección de casos y ficha de extracción   |
| Semanas 3–5   | Recolección y validación de datos clínicos               |
| Semana 6      | Ejecución estandarizada del LLM                          |
| Semanas 7–9   | Adjudicación independiente y resolución de discrepancias |
| Semanas 10–11 | Seguimiento, análisis de implementación y estadística    |
| Semana 12     | Redacción de abstract y manuscrito                       |

Este cronograma es orientativo y supone que los 50 casos están identificados, los registros clínicos son accesibles y las aprobaciones institucionales permiten comenzar el trabajo.

# 15. Recomendaciones metodológicas finales

Hay dos decisiones que considero especialmente importantes para la validez del trabajo.

La primera es conservar el endpoint de concordancia como objetivo primario, pero no como principal argumento de valor clínico. La información más novedosa probablemente surgirá de las recomendaciones adicionales apropiadas y de las barreras que impiden implementarlas.

La segunda es no tratar al LLM actual como si hubiera existido en la fecha del comité. Si no se puede restringir de manera verificable su conocimiento a esa fecha, conviene declarar el análisis como una comparación retrospectiva con evidencia temporalmente adjudicada, y no como una simulación histórica perfecta.

Para avanzar hacia una versión lista para el Comité Ético-Científico, hay una definición relevante: ¿los 50 casos pertenecen a un mismo comité molecular de Clínica Alemana, y de qué período (por ejemplo, 2024–2026)? Esto determinará la ventana de evidencia, el seguimiento disponible y los criterios de elegibilidad.
