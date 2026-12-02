SELECT
    COUNT(*) AS n_rows,
    COUNT(*) FILTER (WHERE label IS NULL OR label NOT BETWEEN 0 AND 4) AS n_invalid_label,
    COUNT(*) FILTER (WHERE is_null_text) AS n_null_text,
    COUNT(*) FILTER (WHERE NOT is_null_text AND word_count = 0) AS n_blank_text,
    COUNT(*) FILTER (WHERE label BETWEEN 0 AND 4 AND word_count > 0) AS n_eligible
FROM review_lengths;
