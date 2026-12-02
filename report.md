# Longitud de las reseñas de Yelp según su puntuación

Las reseñas de **dos estrellas** tienen la mayor mediana, con **116 palabras** entre 130.000 reseñas. Las de **una estrella** tienen el mayor percentil 90, con **326 palabras** entre 130.000 reseñas. Las de **cinco estrellas** tienen la menor mediana y el menor percentil 90 entre los grupos, con 74 y 224 palabras respectivamente para 130.000 reseñas. [Resultados por estrellas](results/02_by_stars.csv)

## Cobertura y calidad

Se analizaron las 650.000 filas de entrenamiento de la revisión fijada en el script de descarga. Hubo 0 etiquetas inválidas, 0 textos nulos y 0 textos vacíos según la definición de separadores del análisis, en cada caso sobre 650.000 filas. Entraron las 650.000 reseñas, distribuidas en grupos de 130.000 por nivel de estrellas. [Perfil de calidad](results/01_quality.csv) · [Resultados por estrellas](results/02_by_stars.csv)

## Longitud por estrellas

| Estrellas | n reseñas | Mediana de palabras | P90 de palabras | n con ≥100 palabras | % con ≥100 palabras | Mediana de caracteres |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 130.000 | 108 | 326 | 69.735 | 53,6423 % | 581 |
| 2 | 130.000 | 116 | 313 | 74.315 | 57,1654 % | 629 |
| 3 | 130.000 | 107 | 284 | 69.537 | 53,4900 % | 582 |
| 4 | 130.000 | 94 | 257 | 61.381 | 47,2162 % | 512 |
| 5 | 130.000 | 74 | 224 | 48.502 | 37,3092 % | 408 |

Cada estadístico usa las reseñas de su fila como denominador. La proporción que llega a 100 palabras es mayor en dos estrellas (74.315 de 130.000) y menor en cinco estrellas (48.502 de 130.000). Al medir caracteres en lugar de palabras, se intercambia el orden de las categorías de una y tres estrellas. Por palabras, sus medianas son 108 y 107 respectivamente. Por caracteres, son 581 y 582. Cada una tiene 130.000 reseñas. [Resultados por estrellas](results/02_by_stars.csv)

## Cómo se comprobaron las cifras

1. Se validó el SHA-256 del Parquet contra el publicado para la revisión elegida. La consulta de calidad contó todas las filas e incidencias. Python volvió a contar 650.000 filas desde el Parquet y reprodujo los resultados de calidad.
2. DuckDB calculó el tamaño de cada grupo, los cuantiles, el umbral de palabras y la mediana de caracteres. Python recorrió el Parquet por lotes y reconstruyó cada cifra con histogramas y cuantiles interpolados. Los recuentos coincidieron exactamente y las métricas coincidieron con la precisión exportada.
3. La suma de los grupos coincidió con las 650.000 filas elegibles. La ejecución verificada pasó todos los controles. [Registro de verificación](results/00_verification.csv) · [Consultas SQL](queries/) · [Contraste en Python](scripts/analyze.py)

Al probar el MCP, Codex usó un nombre de herramienta y un argumento que el servidor rechazó. Se consultó el esquema publicado por el propio servidor, se documentó la llamada con `execute_query` y su argumento `sql`, y la prueba posterior devolvió 650.000 filas y el modo `read_only`. [Instrucciones para Codex](README.md#abrir-la-práctica-en-codex)

## Limitaciones

- La partición fue equilibrada por estrellas. Los porcentajes describen cada grupo del corpus y el corpus carece de información para estimar la frecuencia real de cada puntuación en Yelp.
- «Palabra» significa una secuencia entre separadores ASCII. Las cadenas con signos unidos o ciertos espacios Unicode pueden producir recuentos distintos de los de un tokenizador lingüístico. La longitud en caracteres incluye espacios, saltos de línea y signos.
- Cada fila cuenta como una reseña. El esquema carece de identificadores de reseña, persona y negocio que permitan confirmar duplicados o agrupar por autor o establecimiento.
- Se trata de una comparación descriptiva de la partición de entrenamiento. El texto y las etiquetas por sí solos ofrecen evidencia de asociación y carecen de las variables necesarias para explicar la causa.
