---
name: yelp-dataset
description: Perfilar y usar las etiquetas y el texto de Yelp/yelp_review_full en la práctica.
---

# Dataset Yelp Review Full

- Usa `train.parquet`, con la revisión y el hash de `scripts/download.py`. El dataset también tiene una partición de prueba, fuera de la pregunta.
- `label` es un entero de 0 a 4. Súmale uno para expresar estrellas. `text` contiene la reseña. El esquema usado carece de identificadores de autor, negocio y tiempo.
- Revisa los recuentos observados en `results/01_quality.csv`. Las etiquetas inválidas, los nulos y los textos en blanco se miden antes de filtrar. Una etiqueta inválida puede coincidir con una incidencia de texto.
- El corpus fue equilibrado por estrellas. Usa los tamaños observados como denominadores para esta partición y limita la interpretación a ella.
- Conserva cada fila como unidad de análisis. El texto exacto por sí solo resulta insuficiente para deduplicar.
- Mantén el Parquet y la base bajo `data/`, excluidos de Git.
