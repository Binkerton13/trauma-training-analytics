DROP VIEW IF EXISTS scenario_proficiency_v;
CREATE VIEW scenario_proficiency_v AS
SELECT
    trainee_id,
    AVG(score_percent) AS scenario_proficiency
FROM event_performance_v
WHERE scenario_severity = 'high'
GROUP BY trainee_id;
