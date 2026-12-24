-- Run against pc.db. Percentages use 100 as their scale.
-- Which system takes the lead after promotions? What if we match SSD capacity?
SELECT * FROM comparison ORDER BY segment,offer_rank;
-- Which prices have the same GPU but missing CPU details?
SELECT model,ssd_tb,cpu,ram_gb,price_usd,checked FROM prices WHERE cohort='Peer' ORDER BY price_usd;
-- What is the median of the per-game relative gains? Each game carries one vote.
WITH t AS (
 SELECT *,row_number() OVER(ORDER BY gain_pct) AS pos,count(*) OVER() AS n FROM gpu_pairs
)
SELECT n AS paired_games,round(avg(gain_pct),1) AS median_gain_pct FROM t
WHERE pos IN ((n+1)/2,(n+2)/2) GROUP BY n;
SELECT * FROM gpu_pairs ORDER BY gain_pct DESC;
-- Check the unit of analysis before adding incident counts.
SELECT count(*) AS incidents,count(DISTINCT system_id) AS affected_pcs FROM failures;
SELECT *,round(100.0*rmas/sum(rmas) OVER(),1) AS share_of_returns_pct
FROM components ORDER BY rmas DESC,events DESC;
SELECT * FROM weekly WHERE part='Cooler' ORDER BY week_no;
SELECT * FROM cooler_check;
-- Which simulated GPU cases would a test engineer triage first?
SELECT f.system_id,s.build_week FROM failures f JOIN systems s ON f.system_id=s.id
WHERE f.stage='RMA' AND f.part='GPU' ORDER BY s.build_week;
