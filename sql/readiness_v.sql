DROP VIEW IF EXISTS readiness_v;
CREATE VIEW readiness_v AS
WITH perf AS (
    SELECT
        trainee_id,
        SUM(weighted_score) / SUM(event_weight) AS performance_score
    FROM event_performance_v
    GROUP BY trainee_id
),
att AS (
    SELECT
        tca.trainee_id,
        COUNT(DISTINCT ep.event_id) AS events_attended,
        te.expected_events,
        COUNT(DISTINCT ep.event_id) * 1.0 / NULLIF(te.expected_events, 0) AS attendance_rate
    FROM trainee_cohort_assignments tca
    JOIN (
        SELECT cohort_id, COUNT(event_id) AS expected_events
        FROM training_events
        GROUP BY cohort_id
    ) te ON tca.cohort_id = te.cohort_id
    JOIN event_performance_v ep ON ep.trainee_id = tca.trainee_id
    GROUP BY tca.trainee_id, te.expected_events
)
SELECT
    p.trainee_id,
    p.performance_score,
    COALESCE(s.scenario_proficiency, 0) AS scenario_proficiency,
    a.attendance_rate,
    c.consistency_score,
    (
        0.45 * p.performance_score +
        0.30 * COALESCE(s.scenario_proficiency, 0) +
        0.15 * (a.attendance_rate * 100) +
        0.10 * c.consistency_score
    ) AS readiness_score
FROM perf p
LEFT JOIN scenario_proficiency_v s ON p.trainee_id = s.trainee_id
LEFT JOIN att a ON p.trainee_id = a.trainee_id
LEFT JOIN consistency_v c ON p.trainee_id = c.trainee_id;
