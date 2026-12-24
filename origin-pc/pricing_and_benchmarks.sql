-- Run against pc.db. Percentages use 100 as their scale.
-- Which system takes the lead after promotions? What if we match SSD capacity?
SELECT * FROM comparison ORDER BY segment,offer_rank,model;
-- Compare each system only against listings with the same GPU and SSD capacity.
SELECT cohort,model,ssd_tb,offer_usd,n AS peer_count,peer_median_usd,
       gap_usd,round(100.0*gap_usd/peer_median_usd,1) AS premium_pct
FROM comparison WHERE segment <> 'All peers' ORDER BY premium_pct,model;
-- Match CPU, GPU, RAM capacity and SSD capacity across the two lineups.
SELECT v.model AS vengeance,o.model AS origin,round(o.price_usd-v.price_usd,2) AS origin_minus_vengeance_usd
FROM prices v JOIN prices o USING(cpu,gpu,ram_gb,ssd_tb)
WHERE v.cohort='VENGEANCE' AND o.cohort='ORIGIN PC' ORDER BY o.price_usd;
-- Which prices have the same GPU but missing CPU details?
SELECT model,ssd_tb,cpu,ram_gb,price_usd,checked FROM prices WHERE cohort='Peer' ORDER BY price_usd;
-- What is the median of the per-game relative gains? Each game carries one vote.
WITH t AS (
 SELECT *,row_number() OVER(ORDER BY gain_pct) AS pos,count(*) OVER() AS n FROM gpu_pairs
)
SELECT n AS paired_games,round(avg(gain_pct),1) AS median_gain_pct FROM t
WHERE pos IN ((n+1)/2,(n+2)/2) GROUP BY n;
SELECT * FROM gpu_pairs ORDER BY gain_pct DESC;
