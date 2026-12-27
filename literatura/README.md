# Literatura

[indice.csv](indice.csv) tiene una fila por artículo. Los datos bibliográficos provienen de PubMed, consultado el 26 de diciembre de 2026. `origen` dice qué documento del comité lo cita. `sesion` y `conclusion` están vacías: las completa quien revisa el artículo.

Hoy hay 131 artículos:

- 17 sobre comités moleculares, accionabilidad y hallazgos germinales. Son las referencias del SOP y de ReCOM.
- 88 de la carpeta Evidencia de la Bodega en Drive, con `origen` "Evidencia (Drive)".
- 26 de la carpeta Evidencia del Mac de Jaime (LIT-0107 a LIT-0132), con `origen` "Evidencia (Mac)".

En los artículos de Evidencia (Drive), `biomarcador` es la subcarpeta donde estaba guardado el PDF, no una clasificación revisada. Algunos no corresponden a su carpeta: en FGFR hay artículos sobre CDH1, FBXW7, camonsertib y cirugía mamaria. "sin clasificar" son los que estaban sueltos en la carpeta raíz. Conviene corregir esa columna al completar `sesion` y `conclusion`.

En los de Evidencia (Mac), que no tenía subcarpetas, `biomarcador` es una propuesta de Claude según el tema del artículo. "CDK4/6" reúne los de resistencia y tratamiento con inhibidores de ciclinas en mama, incluidos los de BRCA y recombinación homóloga.

La columna `pdf` enlaza la copia del artículo en la [carpeta de literatura de Drive](https://drive.google.com/drive/folders/1KI_ZKyMoFQP3XoaaqKuwWpVoJSXdkmBs). La tienen 128 artículos; a los otros 3, citados por ReCOM (LIT-0010, LIT-0011 y LIT-0013), les falta el PDF, pero su texto completo es gratuito en PMC.

El ID LIT-0018 está retirado y no se reutiliza. Correspondía a una revisión sobre CAR T que no está en la carpeta: el PDF era un póster (27P) que solo la citaba.

PubMed no informa retractaciones en los 114 artículos de Evidencia. Once tienen alguna corrección publicada: LIT-0020, 0030, 0039, 0050, 0059, 0088, 0092, 0104, 0106, 0111 y 0118.

## Falta indexar

De los 116 PDF revisados en la carpeta de la Bodega en Drive, 26 no están en el índice:

- 24 son pósteres y presentaciones de congresos. Hay copia en la subcarpeta Congresos de Drive.
- 1 es un póster que dice contener datos no publicados y pide no copiarlo. No se copió.
- 1 es un libro sobre neoplasias neuroendocrinas. No se copió.

Los otros 90 corresponden a 89 artículos, porque el de Morris (LIT-0106) estaba dos veces.

Entre los de congresos está la actualización del estudio PHAROS (BRAF V600E). Existe un artículo casi del mismo título (doi:10.1016/j.jtho.2025.05.023), pero el PDF es la presentación de ESMO 2024.

Tampoco se revisaron los archivos de Word, Excel y PowerPoint de esa carpeta. Seis PDF quedaron fuera porque son o podrían ser de pacientes.

La revisión de HER2 está en [este documento](https://claude.ai/artifact/8SsU9pMdowMyT2BLbeoARv).

## Correcciones para ReCOM

PubMed resuelve dos dudas marcadas en su bibliografía:

- La referencia 7 (doi:10.1200/PO.21.00524) tiene como primera autora a Miller RW, no a Patel.
- La referencia 8, de Scheiter y colaboradores, está en la fila con PMID 36572733 del índice, con su revista y año.

## Agregar un artículo

Copiar la última fila, subir el número del ID y completar al menos biomarcador, título, DOI y sesión. El PDF se guarda en la carpeta de Drive y su enlace va en la columna `pdf`; no se sube a este repositorio.
