DROP VIEW IF EXISTS consistency_v;
CREATE VIEW consistency_v AS
SELECT
    trainee_id,
    CASE WHEN (100 - stddev_val - (avg_crit * 5) - ((max_attempt - 1) * 10)) < 0
         THEN 0
         ELSE (100 - stddev_val - (avg_crit * 5) - ((max_attempt - 1) * 10))
    END AS consistency_score
FROM (
    SELECT
        trainee_id,
        AVG(critical_errors_count) AS avg_crit,
        MAX(attempt_number) AS max_attempt,
        COUNT(*) AS cnt,
        CASE WHEN COUNT(*) > 1
             THEN SQRT(
                 (SUM(score_percent * score_percent) - (SUM(score_percent) * SUM(score_percent) / COUNT(*)))
                 / (COUNT(*) - 1)
             )
             ELSE 0
        END AS stddev_val
    FROM event_performance_v
    GROUP BY trainee_id
) sub;
