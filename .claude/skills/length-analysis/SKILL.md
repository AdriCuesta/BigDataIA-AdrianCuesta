---
name: length-analysis
description: Comparar longitudes de reseñas por estrellas y comprobar los resultados con SQL y Python.
---

# Método de análisis de longitudes

1. Construye la base desde el Parquet verificado. Define palabra como una secuencia entre separadores ASCII (U+0009 a U+000D o U+0020). Cuenta caracteres como puntos de código, incluidos espacios.
2. Perfila la fuente y limita los grupos a etiquetas válidas con al menos una palabra.
3. Por estrellas, calcula el tamaño del grupo, la mediana y el percentil 90 interpolados, el numerador y porcentaje del umbral inclusivo de 100 palabras y la mediana de caracteres.
4. Calcula el mismo resumen desde el Parquet en Python con histogramas por grupo. Comprueba los recuentos, cuantiles y porcentajes frente a SQL. Cuadra el total elegible con la suma por estrellas.
5. Lee los CSV verificados para actualizar el informe. Muestra los denominadores y comprueba si el orden por mediana cambia al usar caracteres. Describe las diferencias como asociaciones.
