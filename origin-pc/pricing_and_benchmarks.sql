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
