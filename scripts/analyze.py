import csv
import math
import re
from collections import Counter

import duckdb

from download import PARQUET, ROOT, has_expected_hash
from prepare import DATABASE

WORD = re.compile(r"[^\x09-\x0D\x20]+")
RESULTS = ROOT / "results"


def quantile(histogram, size, probability):
    position = (size - 1) * probability
    lower = math.floor(position)
    upper = math.ceil(position)
    cumulative = 0
    for value, count in sorted(histogram.items()):
        previous = cumulative
        cumulative += count
        if previous <= lower < cumulative:
            lower_value = value
        if upper < cumulative:
            return lower_value + (value - lower_value) * (position - lower)
    raise ValueError("Cuantil fuera del histograma.")


def reference_results():
    quality = [0, 0, 0, 0, 0]
    words = [Counter() for _ in range(5)]
    characters = [Counter() for _ in range(5)]
    with duckdb.connect() as connection:
        rows = connection.execute(
            "SELECT label, text FROM READ_PARQUET(?)", [str(PARQUET)]
        )
        while batch := rows.fetchmany(8192):
            for label, body in batch:
                quality[0] += 1
                invalid = label is None or label not in range(5)
                quality[1] += invalid
                if body is None:
                    quality[2] += 1
                    continue
                word_count = sum(1 for _ in WORD.finditer(body))
                if word_count == 0:
                    quality[3] += 1
                elif not invalid:
                    quality[4] += 1
                    words[label][word_count] += 1
                    characters[label][len(body)] += 1

    counts = []
    for label, histogram in enumerate(words):
        size = sum(histogram.values())
        if not size:
            continue
        long_reviews = sum(count for length, count in histogram.items() if length >= 100)
        counts.append(
            (label + 1, size, quantile(histogram, size, 0.5),
             quantile(histogram, size, 0.9), long_reviews,
             round(100 * long_reviews / size, 4),
             quantile(characters[label], size, 0.5))
        )
    return [tuple(quality)], counts


def verify(actual, expected, name):
    if len(actual) != len(expected):
        raise ValueError(f"{name}: distinto número de filas en SQL y Python.")
    for observed_row, expected_row in zip(actual, expected, strict=True):
        for observed, reference in zip(observed_row, expected_row, strict=True):
            if not math.isclose(observed, reference, rel_tol=0, abs_tol=0.00005):
                raise ValueError(f"{name}: SQL {observed_row} difiere de Python {expected_row}.")


def main():
    if not has_expected_hash(PARQUET):
        raise SystemExit("Ejecuta primero uv run --locked scripts/download.py.")

    expected_results = reference_results()
    outputs = []
    with duckdb.connect(str(DATABASE), read_only=True) as connection:
        queries = sorted((ROOT / "queries").glob("*.sql"))
        for path, expected in zip(queries, expected_results, strict=True):
            result = connection.execute(path.read_text(encoding="utf-8"))
            headings = [column[0] for column in result.description]
            rows = result.fetchall()
            verify(rows, expected, path.name)
            outputs.append((path.stem, [headings, *rows]))

    quality = outputs[0][1][1]
    groups = outputs[1][1][1:]
    if quality[4] != sum(row[1] for row in groups):
        raise ValueError("El total elegible no coincide con la suma por estrellas.")

    RESULTS.mkdir(exist_ok=True)
    for name, rows in outputs:
        path = RESULTS / f"{name}.csv"
        with path.open("w", encoding="utf-8", newline="") as stream:
            csv.writer(stream, lineterminator="\n").writerows(rows)
    with (RESULTS / "00_verification.csv").open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream, lineterminator="\n").writerows([
            ("check", "status", "n_reviews"),
            ("quality_sql_vs_python", "ok", quality[0]),
            ("metrics_sql_vs_python", "ok", quality[4]),
            ("group_counts_sum_to_eligible", "ok", quality[4]),
        ])
    print("Consultas contrastadas con Python y resultados guardados en results/.")


if __name__ == "__main__":
    main()
