-- Run against pc.db. Percentages use 100 as their scale.
-- Check the unit of analysis before adding incident counts.
SELECT count(*) AS incidents,count(DISTINCT system_id) AS affected_pcs FROM failures;
SELECT *,round(100.0*rmas/sum(rmas) OVER(),1) AS share_of_returns_pct
FROM components ORDER BY rmas DESC,events DESC;
SELECT * FROM weekly WHERE part='Cooler' ORDER BY week_no;
SELECT * FROM cooler_check;
-- Which simulated GPU cases would a test engineer triage first?
SELECT f.system_id,s.build_week FROM failures f JOIN systems s ON f.system_id=s.id
WHERE f.stage='RMA' AND f.part='GPU' ORDER BY s.build_week;
