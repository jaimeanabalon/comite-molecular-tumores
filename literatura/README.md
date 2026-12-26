# Literatura

[indice.csv](indice.csv) tiene una fila por artículo. Los datos bibliográficos provienen de PubMed, consultado el 26 de diciembre de 2026. `origen` dice qué documento del comité lo cita. `sesion` y `conclusion` están vacías: las completa quien revisa el artículo.

Hoy hay 105 artículos:

- 17 sobre comités moleculares, accionabilidad y hallazgos germinales. Son las referencias del SOP y de ReCOM.
- 88 de la carpeta Evidencia de la Bodega en Drive, con `origen` "Evidencia (Drive)".

En los artículos de Evidencia, `biomarcador` es la subcarpeta donde estaba guardado el PDF, no una clasificación revisada. Algunos no corresponden a su carpeta: en FGFR hay artículos sobre CDH1, FBXW7, camonsertib y cirugía mamaria. "sin clasificar" son los que estaban sueltos en la carpeta raíz. Conviene corregir esa columna al completar `sesion` y `conclusion`.

El artículo sobre terapia CAR T en tumores sólidos (PMID 27860544) se identificó solo por el DOI, porque no se pudo leer el título del PDF.

PubMed no informa retractaciones en los 88 artículos de Evidencia. Ocho tienen una corrección publicada: LIT-0020, 0030, 0039, 0050, 0059, 0088, 0092 y 0104.

## Falta indexar

De los 116 PDF revisados, 27 no están en el índice:

- 2 son copias de un mismo artículo sin título legible, en la raíz y en ALK. Podría ser Morris y colaboradores, Science 1994 (doi:10.1126/science.8122112). Falta confirmarlo.
- 25 parecen pósteres, resúmenes o presentaciones de congresos, y no se buscaron uno por uno en PubMed. Uno de la carpeta General dice que contiene datos no publicados y pide no copiarlo.

Entre esos 25 está la actualización del estudio PHAROS (BRAF V600E). Existe un artículo casi del mismo título (doi:10.1016/j.jtho.2025.05.023), pero el PDF parece ser el póster.

Tampoco se revisaron los archivos de Word, Excel y PowerPoint de esa carpeta. Seis PDF quedaron fuera porque son o podrían ser de pacientes.

La revisión de HER2 está en [este documento](https://claude.ai/artifact/8SsU9pMdowMyT2BLbeoARv).

## Correcciones para ReCOM

PubMed resuelve dos dudas marcadas en su bibliografía:

- La referencia 7 (doi:10.1200/PO.21.00524) tiene como primera autora a Miller RW, no a Patel.
- La referencia 8, de Scheiter y colaboradores, está en la fila con PMID 36572733 del índice, con su revista y año.

## Agregar un artículo

Copiar la última fila, subir el número del ID y completar al menos biomarcador, título, DOI y sesión. No subir el PDF.
