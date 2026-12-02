# Reglas de análisis de Yelp

1. Usa la revisión y el SHA-256 de `scripts/download.py`. El contenido de la rama principal del dataset puede cambiar.
2. Analiza únicamente `train`. Esta partición define el universo de la pregunta y mezclar `test` cambiaría los denominadores.
3. Convierte la etiqueta en estrellas con `label + 1` solo para etiquetas entre 0 y 4. La codificación del Parquet empieza en cero.
4. Cuenta las etiquetas inválidas y los textos nulos o formados solo por separadores antes de excluirlos. Las exclusiones determinan el denominador de cada grupo y pueden solaparse con las etiquetas inválidas.
5. Trata cada fila como una observación y conserva los textos repetidos. Faltan identificadores de reseña, usuario y negocio para distinguir duplicados de coincidencias legítimas.
6. Cuenta secuencias separadas por espacios ASCII y mide caracteres como puntos de código Unicode. La puntuación y los espacios influyen de manera distinta en las dos métricas.
7. Calcula la mediana y el percentil 90 por estrellas con interpolación lineal. La mediana describe el centro y el percentil 90 permite comparar la parte alta de la distribución.
8. Acompaña cada estadístico de su tamaño de grupo y cada porcentaje de su numerador. Coteja el resultado SQL con el recuento en Python sobre el Parquet y guarda los resultados en `results/`.
9. Limita la interpretación a la partición estudiada. El diseño equilibrado por estrellas y la ausencia de otras variables impiden estimar la distribución general de Yelp o atribuir causas.
10. Usa el MCP para consultar la base en solo lectura y guarda los cambios metodológicos en SQL o scripts. Así se puede reconstruir el resultado desde el Parquet.
