PRAGMA foreign_keys = ON;
CREATE TABLE systems(id INTEGER PRIMARY KEY, build_week TEXT NOT NULL);
CREATE TABLE failures(
 id INTEGER PRIMARY KEY, system_id INTEGER NOT NULL REFERENCES systems(id),
 part TEXT NOT NULL, stage TEXT NOT NULL CHECK(stage IN ('Factory test','RMA')),
 UNIQUE(system_id,part)
);
CREATE INDEX component_check ON failures(part,system_id,stage);
CREATE TABLE prices(
 cohort TEXT NOT NULL CHECK(cohort IN ('ORIGIN PC','Peer')), model TEXT PRIMARY KEY,
 gpu TEXT NOT NULL, ssd_tb INTEGER NOT NULL CHECK(ssd_tb>0),
 list_usd REAL CHECK(list_usd>=price_usd), price_usd REAL NOT NULL CHECK(price_usd>0),
 cpu TEXT, ram_gb INTEGER, motherboard TEXT, psu TEXT, color TEXT,
 checked TEXT NOT NULL, source TEXT NOT NULL
);
CREATE TABLE benchmarks(
 publisher TEXT NOT NULL, gpu TEXT NOT NULL, game TEXT NOT NULL,
 resolution TEXT NOT NULL, mode TEXT NOT NULL, avg_fps REAL NOT NULL CHECK(avg_fps>0),
 source TEXT NOT NULL, PRIMARY KEY(publisher,gpu,game,resolution,mode)
);
-- Keep the original peer median independent of the three ORIGIN quotes.
CREATE VIEW peer_medians AS
WITH pool AS (
 SELECT 'All peers' AS segment, price_usd FROM prices WHERE cohort='Peer' AND gpu='RTX 5070 Ti'
 UNION ALL
 SELECT '2 TB peers', price_usd FROM prices WHERE cohort='Peer' AND gpu='RTX 5070 Ti' AND ssd_tb=2
), ranked AS (
 SELECT *,row_number() OVER(PARTITION BY segment ORDER BY price_usd) AS pos,
 count(*) OVER(PARTITION BY segment) AS n FROM pool
)
SELECT segment,n,avg(price_usd) AS median_usd FROM ranked
WHERE pos IN ((n+1)/2,(n+2)/2) GROUP BY segment,n;
CREATE VIEW comparison AS
SELECT model,segment,n,list_usd,price_usd AS offer_usd, list_usd-price_usd AS saving_usd,
 round(median_usd,2) AS peer_median_usd,round(price_usd-median_usd,2) AS gap_usd,
 round(100.0*(price_usd/median_usd-1),2) AS gap_pct,
 rank() OVER(PARTITION BY segment ORDER BY list_usd) AS list_rank,
 rank() OVER(PARTITION BY segment ORDER BY price_usd) AS offer_rank
FROM prices CROSS JOIN peer_medians WHERE cohort='ORIGIN PC';
-- Join only within one publisher, game, resolution and rendering mode.
CREATE VIEW gpu_pairs AS
SELECT a.publisher,a.game,a.resolution,a.mode,a.avg_fps AS rx6800xt_fps,
 b.avg_fps AS rtx5070ti_fps,round(100*(b.avg_fps/a.avg_fps-1),2) AS gain_pct,a.source
FROM benchmarks a JOIN benchmarks b USING(publisher,game,resolution,mode)
WHERE a.gpu='RX 6800 XT' AND b.gpu='RTX 5070 Ti';
CREATE VIEW components AS
SELECT part,sum(stage='Factory test') AS factory,sum(stage='RMA') AS rmas,
 count(*) AS events,round(100.0*count(DISTINCT system_id)/(SELECT count(*) FROM systems),2) AS pct_systems
FROM failures GROUP BY part;
-- Assign weeks at build time, preserving weeks and components with no incidents.
CREATE VIEW cohorts AS
SELECT id, build_week,dense_rank() OVER(ORDER BY build_week) AS week_no FROM systems;
CREATE VIEW weekly AS
SELECT s.week_no,s.build_week,c.part,count(s.id) AS built,
 count(f.id) AS events,count(CASE WHEN f.stage='Factory test' THEN 1 END) AS factory,
 count(CASE WHEN f.stage='RMA' THEN 1 END) AS rmas,
 round(100.0*count(f.id)/count(s.id),3) AS pct_systems
FROM cohorts s CROSS JOIN (SELECT DISTINCT part FROM failures) c
LEFT JOIN failures f ON s.id=f.system_id AND c.part=f.part
GROUP BY s.week_no,s.build_week,c.part;
CREATE VIEW cooler_check AS
SELECT CASE WHEN week_no BETWEEN 7 AND 9 THEN 'Weeks 7-9' ELSE 'Other weeks' END AS period,
 sum(events) AS cases,sum(built) AS built,100.0*sum(events)/sum(built) AS pct_systems
FROM weekly WHERE part='Cooler' GROUP BY period;
