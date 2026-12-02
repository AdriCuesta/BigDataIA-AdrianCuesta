# Longitud de las reseñas de Yelp por estrellas

Práctica del seminario de Big Data con IA, realizada con Codex. La [pregunta](question.md) se responde en el [informe](report.md) con los CSV de [resultados](results/).

## Reproducir el análisis

Instala Git y [uv](https://docs.astral.sh/uv/getting-started/installation/). Abre la terminal en la raíz de la práctica, donde están `pyproject.toml` y este archivo. Ejecuta los comandos en orden:

```sh
uv sync --locked
uv run --locked scripts/download.py
uv run --locked scripts/prepare.py
uv run --locked scripts/analyze.py
```

La descarga inicial ocupa unos 299 MB. El script descarga la partición de entrenamiento de una revisión fija de [Yelp Review Full](https://huggingface.co/datasets/Yelp/yelp_review_full) y valida su SHA-256. La preparación crea `data/analysis.duckdb` con las etiquetas, los indicadores de calidad y las longitudes. La base de consulta omite el texto original.

El análisis ejecuta los SQL de `queries/` y contrasta sus resultados con un recálculo de Python sobre el Parquet. Al completarse escribe los CSV de `results/`. Si el contraste falla, el script termina con error antes de actualizar los CSV. En una copia Git, `git diff --exit-code -- results/` permite comparar los CSV regenerados con los publicados.

## Abrir la práctica en Codex

Abre esta carpeta como proyecto de Codex o ejecuta `codex` desde su raíz. `AGENTS.md` enlaza las reglas y `.agents/skills/` contiene las habilidades para Codex. Se conservan `CLAUDE.md` y `.claude/skills/` para la estructura exigida por el enunciado.

Al abrir el repositorio por primera vez, márcalo como proyecto de confianza para que Codex cargue `.codex/config.toml`. Después de preparar la base, ejecuta `codex mcp get duckdb` desde la raíz para comprobar que la CLI reconoce el servidor. [Configuración de proyectos en Codex](https://learn.chatgpt.com/docs/config-file/config-basic#configuration-precedence).

El servidor usa la ruta relativa `data/analysis.duckdb` y abre la base local en solo lectura por defecto. La plantilla `.mcp.json.example` describe el mismo servidor para el formato requerido por la práctica. [Servidor MotherDuck](https://github.com/motherduckdb/mcp-server-motherduck).

Para comprobar el servidor, usa la herramienta `execute_query` con `SELECT label + 1 AS stars, COUNT(*) AS n FROM review_lengths GROUP BY label ORDER BY stars` en su argumento `sql`. Para reproducir las cifras del informe, usa el script de análisis, que incluye el contraste con Python.

## Archivos de entrega

- `question.md`, `CLAUDE.md`, `AGENTS.md` y las habilidades contienen la pregunta y las reglas de trabajo.
- `queries/` y `scripts/` reconstruyen y comprueban los resultados.
- `results/` y `report.md` recogen las cifras verificadas y su interpretación.
- `data/`, el entorno virtual y los archivos locales con credenciales están excluidos por `.gitignore`.
