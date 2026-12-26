**Objetivo y alcance**

Este manual proporciona un marco práctico y estandarizado para que oncólogos, patólogos moleculares y demás miembros del molecular tumor board (MTB) interpreten de forma sistemática los informes de secuenciación de nueva generación (NGS) en oncología, previo a la discusión y formulación de recomendaciones terapéuticas. Complementa (no reemplaza) el SOP institucional del MTB.

---

**1. Antes de leer el informe: contexto pre-analítico**

Antes de interpretar cualquier alteración, verificar:

- **Tipo de muestra**: tejido tumoral fresco/FFPE vs. biopsia líquida (ctDNA). El origen determina la sensibilidad, el tipo de artefactos esperables y la interpretabilidad de la VAF (Krebs et al., JAMA Oncology, 2022).
- **Tamaño y diseño del panel**: paneles dirigidos (20-50 genes) vs. paneles amplios (300-600+ genes, p. ej. FoundationOne CDx de 324 genes o Tempus xT de 648 genes) vs. secuenciación de exoma completo. El tamaño del panel condiciona directamente la fiabilidad de métricas genómicas globales como el TMB (Tsimberidou et al., Nature Reviews Clinical Oncology, 2023).
- **Muestra pareada (tumor-normal) vs. solo tumor**: sin muestra germinal pareada, la discriminación entre variante somática y germinal, y el cálculo del TMB, pueden verse confundidos por polimorfismos germinales, especialmente relevante según el trasfondo étnico del paciente (Naso, Lo y Sholl, Journal of Surgical Oncology, 2023).
- **Profundidad de cobertura y umbral de VAF de detección** utilizado por el laboratorio (típicamente ≥2% para SNV/indels en paneles clínicos).

---

**2. Estructura esperada de un informe de NGS de calidad**

Un informe bien construido debe incluir, como mínimo:

1. Identificación del paciente, tipo tumoral, tipo de muestra y método de obtención.
2. Metodología: plataforma, panel utilizado, genes cubiertos, límites de detección y limitaciones técnicas explícitas.
3. Listado de alteraciones detectadas, clasificadas por niveles de importancia clínica (nunca todas mezcladas sin jerarquía).
4. Firmas genómicas globales cuando aplique: TMB, estado de MSI/dMMR, HRD.
5. Recomendaciones terapéuticas correlacionadas con hallazgos histológicos y clínicos, de forma concisa (Li et al., AMP/ASCO/CAP Guideline, 2017).

---

**3. Clasificación de variantes por significancia clínica: el sistema de 4 niveles AMP/ASCO/CAP**

Toda alteración detectada debe clasificarse en uno de cuatro niveles (tiers), reportados en orden descendente de importancia clínica; no se recomienda incluir variantes de Tier IV (benignas/probablemente benignas) en el informe (Li et al., AMP/ASCO/CAP Guideline, 2017):

<mdtable>
| Tier | Definición | Ejemplo de evidencia |
|------|-----------|----------------------|
| Tier I | Significancia clínica fuerte (Nivel A/B) | Biomarcador con terapia aprobada por FDA, incluida en guías profesionales, o con evidencia robusta de estudios bien diseñados | 
| Tier II | Significancia clínica potencial (Nivel C/D) | Terapia aprobada por FDA para otro tipo tumoral, terapias en investigación, o series/casos pequeños |
| Tier III | Significancia clínica desconocida (VUS) | Sin evidencia suficiente de asociación diagnóstica, pronóstica o terapéutica |
| Tier IV | Benigna o probablemente benigna | No se recomienda incluir en el informe |
</mdtable>

Este sistema de actionability (AMP/ASCO/CAP) es distinto y complementario del sistema de **patogenicidad** de 5 niveles (ClinGen/CGC/VICC): patogénica, probablemente patogénica, variante de significado incierto (VUS), probablemente benigna, benigna. El primero responde "¿esta alteración cambia el manejo clínico?"; el segundo responde "¿esta alteración es biológicamente relevante/causal?". Ambos ejes deben distinguirse explícitamente al leer un informe (Lin et al., NPJ Precision Oncology, 2025).

Es importante recordar que la reproducibilidad interobservador en la clasificación de variantes, incluso entre laboratorios que usan el marco AMP/ASCO/CAP, no es perfecta: en un ejercicio de calibración de la AMP con 134 participantes, solo el 59% coincidió con la clasificación de consenso del grupo de trabajo para 11 variantes evaluadas — esto justifica la discusión colegiada en el MTB antes de traducir cualquier tier en una recomendación firme.

---

**4. Escalas complementarias de accionabilidad terapéutica**

Además de AMP/ASCO/CAP, distintos marcos coexisten en la práctica y en las bases de conocimiento (OncoKB, CIViC, Cancer Genome Interpreter, JAX-CKB, MolecularMatch, ESCAT). Todos comparten elementos comunes al asignar el nivel de evidencia: origen de la evidencia (clínica, preclínica, predicha), concordancia de tipo tumoral, categoría de respuesta (sensibilidad vs. resistencia) y magnitud del beneficio clínico (Tsimberidou et al., Nature Reviews Clinical Oncology, 2023). El siguiente esquema resume cómo estos elementos se integran en la jerarquía de evidencia utilizada por los MTB para decidir accionabilidad:

<visual>Figure 2[14]</visual>

La heterogeneidad estructural entre bases de conocimiento (OncoKB, CIViC, CGI, JAX-CKB, MolecularMatch, PMKB) ha motivado esfuerzos de armonización, como el meta-knowledgebase de la Variant Interpretation for Cancer Consortium (VICC), que mapea cada elemento (gen, variante, enfermedad, fármaco, evidencia) a estándares comunes (HGNC, ChEMBL, Disease Ontology, ClinGen Allele Registry, AMP/ASCO/CAP) para permitir búsquedas agregadas — por ejemplo, para BRAF V600E, la agregación reveló interpretaciones desde el Nivel A hasta el D en las seis bases consultadas (Wagner et al., Nature Genetics, 2020).

---

**5. Interpretación de firmas genómicas globales**

**Tumor Mutational Burden (TMB)**
- Se cuantifica como mutaciones somáticas por megabase (mut/Mb).
- TMB-H se define generalmente como ≥10 mut/Mb y se asocia con mayor probabilidad de respuesta a inhibidores de checkpoint inmunológico across múltiples tipos tumorales (Tsimberidou et al., Nature Reviews Clinical Oncology, 2023; Shimozaki et al., Scientific Reports, 2021).
- Requiere paneles >1 Mb (idealmente exoma completo) para una estimación fiable; paneles pequeños generan valores de TMB poco confiables, especialmente cerca del punto de corte clínico (Naso, Lo y Sholl, Journal of Surgical Oncology, 2023).
- La estrategia de filtrado bioinformático y el uso de muestra pareada vs. solo tumor pueden alterar sustancialmente el valor reportado — verificar siempre la metodología del laboratorio antes de actuar sobre un TMB límite.

**Microsatellite Instability (MSI) / deficiencia de reparación de errores de apareamiento (dMMR)**
- MSI-H/dMMR se asocia con respuesta favorable a inmunoterapia y constituye un biomarcador agnóstico de histología para aprobación de pembrolizumab (Tsimberidou et al., Nature Reviews Clinical Oncology, 2023; Colomer et al., EClinicalMedicine, 2020).
- Los criterios para definir MSI-H son dependientes del ensayo utilizado (PCR vs. NGS); ante resultados discordantes o inconclusos, se recomienda confirmación ortogonal con IHC de proteínas MMR o PCR.
- El siguiente algoritmo resume el abordaje recomendado para determinar elegibilidad a inmunoterapia según estado de MSI por NGS, incluyendo el manejo de resultados inconclusos y la consideración de TMB como biomarcador alternativo en tumores MSS:

<visual>Figure 3[20]</visual>

**Homologous Recombination Deficiency (HRD)**
- Se infiere a partir de patrones de sustitución, inserción/deleción y reordenamiento asociados a disfunción de genes de reparación por recombinación homóloga (p. ej. BRCA1/2); modelos como HRDetect permiten identificar tumores HRD, potencialmente sensibles a inhibidores de PARP (Colomer et al., EClinicalMedicine, 2020).

---

**6. Variant Allele Frequency (VAF): la clave para distinguir somático de germinal y para monitorización**

- La VAF ayuda a distinguir mutaciones somáticas de germinales: variantes con VAF cercana al 50% (o 100% en homocigosis/pérdida de heterocigosidad) sugieren origen germinal y ameritan derivación a consejería genética y confirmación con prueba germinal dedicada.
- En ctDNA, la VAF depende también de la fracción tumoral circulante ("tumor fraction"), que indica la robustez global de la prueba; una fracción tumoral baja limita la sensibilidad para detectar alteraciones clínicamente relevantes.
- La hematopoyesis clonal de potencial indeterminado (CHIP) es una fuente reconocida de falsos positivos en ctDNA, particularmente en genes como TP53, DNMT3A o TET2, y debe considerarse explícitamente ante variantes con VAF baja y discordantes con el perfil tumoral conocido.
- El seguimiento longitudinal de la VAF de alteraciones específicas (p. ej. EGFR, TP53, BRCA2) a lo largo del tiempo permite monitorizar respuesta al tratamiento y emergencia de resistencia.

El siguiente informe anotado de ctDNA ilustra estos elementos clave —fracción tumoral, VAF, CHIP como ruido biológico, profundidad de secuenciación y monitorización longitudinal— y sirve como herramienta educativa para la lectura crítica de informes de biopsia líquida:

<visual>Figure 2[21]</visual>

---

**7. Alteraciones estructurales: fusiones y variantes de número de copia**

- Las fusiones génicas (p. ej. NTRK, ALK, ROS1) constituyen biomarcadores agnósticos de histología con terapias aprobadas (larotrectinib, entrectinib) y no todas las plataformas de NGS las detectan con la misma sensibilidad — verificar explícitamente si el panel utilizado cubre detección de fusiones por ADN, ARN o ambos (Colomer et al., EClinicalMedicine, 2020).
- Las variantes de número de copia (amplificaciones/deleciones) requieren umbrales de copy number definidos por el laboratorio (p. ej. CN ≥5 como ganancia) y su interpretación clínica depende del gen y del contexto tumoral específico.

---

**8. Variantes de significado incierto (VUS): un problema central**

Aproximadamente la mitad de las variantes detectadas en muestras de pacientes son VUS. Un enfoque estructurado en tres pasos —determinar accionabilidad del gen, clasificar significancia funcional (activadora, inactivadora, neomórfica, desconocida, probablemente benigna) y mapear a niveles de accionabilidad ("Sí: basado en literatura", "Sí: inferido", "Potencialmente", "Desconocido", "No")— permite priorizar qué VUS podrían justificar testing funcional adicional o discusión ampliada en el MTB:

<visual>Figure 1[13]</visual>

---

**9. Flujo de trabajo integrado: del dato crudo a la recomendación del MTB**

Plataformas institucionales de curación (p. ej. Molecular Oncology Almanac, Molecular Tumor Board Portal, PORI/GraphKB) ilustran el flujo típico: variantes somáticas/germinales, CNV y fusiones se anotan contra bases de conocimiento externas y bases propias, se prioriza por relevancia clínica/biológica, y el resultado alimenta un informe que se somete a revisión del MTB, con posibilidad de retroalimentación (curación manual) hacia la base de conocimiento. Este ciclo de revisión experta es lo que permite mantener actualizada la interpretación ante la evolución constante de la evidencia.

---

**10. Lista de verificación rápida para la lectura de un informe de NGS en el MTB**

- ¿Cuál es el tipo de muestra (tejido vs. ctDNA) y cuál es la fracción tumoral/pureza tumoral reportada?
- ¿El panel utilizado es lo suficientemente amplio para validar el TMB reportado (>1 Mb)?
- ¿Cada alteración está clasificada explícitamente por tier de accionabilidad (AMP/ASCO/CAP) y no solo listada?
- ¿Alguna variante sugiere origen germinal por su VAF (~50% o ~100%) y amerita derivación a genética clínica?
- ¿El estado de MSI/dMMR y TMB son concordantes con el fenotipo tumoral esperado, o requieren confirmación ortogonal?
- ¿Existe alguna VUS en un gen de alta relevancia biológica que amerite discusión ampliada o testing funcional?
- ¿La recomendación terapéutica propuesta está anclada en evidencia de nivel A/B (ESCAT/OncoKB) o corresponde a uso fuera de indicación con nivel de evidencia más débil?

---

Este manual debe revisarse periódicamente junto con el SOP del MTB, dado que la interpretación de variantes es un campo en evolución continua y la clasificación de cualquier alteración en diagnóstico, pronóstico o terapia debe reevaluarse de forma constante conforme surge nueva evidencia (Li et al., AMP/ASCO/CAP Guideline, 2017).
