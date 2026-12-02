SELECT
    label + 1 AS stars,
    COUNT(*) AS n_reviews,
    MEDIAN(word_count) AS median_words,
    QUANTILE_CONT(word_count, 0.90) AS p90_words,
    COUNT(*) FILTER (WHERE word_count >= 100) AS n_at_least_100_words,
    ROUND(100.0 * COUNT(*) FILTER (WHERE word_count >= 100) / COUNT(*), 4) AS pct_at_least_100_words,
    MEDIAN(character_count) AS median_characters
FROM review_lengths
WHERE label BETWEEN 0 AND 4 AND word_count > 0
GROUP BY label
ORDER BY stars;
