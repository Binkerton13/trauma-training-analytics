DROP VIEW IF EXISTS event_performance_v;
CREATE VIEW event_performance_v AS
SELECT
    a.trainee_id,
    a.event_id,
    e.event_type,
    a.score_percent,
    a.critical_errors_count,
    a.attempt_number,
    CASE
        WHEN e.event_type = 'lecture' THEN 0.5
        WHEN e.event_type = 'simulation' THEN 1.0
        WHEN e.event_type = 'scenario' THEN 1.5
        WHEN e.event_type = 'exam' THEN 2.0
        ELSE 1.0
    END AS event_weight,
    a.score_percent *
        CASE
            WHEN e.event_type = 'lecture' THEN 0.5
            WHEN e.event_type = 'simulation' THEN 1.0
            WHEN e.event_type = 'scenario' THEN 1.5
            WHEN e.event_type = 'exam' THEN 2.0
            ELSE 1.0
        END AS weighted_score,
    a.scenario_severity
FROM assessments a
JOIN training_events e
    ON a.event_id = e.event_id;
