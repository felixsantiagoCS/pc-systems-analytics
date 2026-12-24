PRAGMA foreign_keys = ON;
CREATE TABLE systems(id INTEGER PRIMARY KEY, build_week TEXT NOT NULL);
CREATE TABLE failures(
 id INTEGER PRIMARY KEY, system_id INTEGER NOT NULL REFERENCES systems(id),
 part TEXT NOT NULL, stage TEXT NOT NULL CHECK(stage IN ('Factory test','RMA')),
 UNIQUE(system_id,part)
);
CREATE INDEX component_check ON failures(part,system_id,stage);
CREATE TABLE prices(
 cohort TEXT NOT NULL CHECK(cohort IN ('ORIGIN PC','VENGEANCE','Peer')), model TEXT PRIMARY KEY,
 gpu TEXT NOT NULL, ssd_tb INTEGER NOT NULL CHECK(ssd_tb>0),
 list_usd REAL CHECK(list_usd>=price_usd), price_usd REAL NOT NULL CHECK(price_usd>0),
 cpu TEXT, ram_gb INTEGER, motherboard TEXT, psu TEXT, color TEXT,
 checked TEXT NOT NULL, source TEXT NOT NULL, sku TEXT UNIQUE
);
CREATE TABLE benchmarks(
 publisher TEXT NOT NULL, gpu TEXT NOT NULL, game TEXT NOT NULL,
 resolution TEXT NOT NULL, mode TEXT NOT NULL, avg_fps REAL NOT NULL CHECK(avg_fps>0),
 source TEXT NOT NULL, PRIMARY KEY(publisher,gpu,game,resolution,mode)
);
-- Exclude both focal brands from every baseline. Retain repeated offers as listings.
CREATE VIEW peer_medians AS
WITH peers AS (
 SELECT ssd_tb,price_usd FROM prices WHERE cohort='Peer' AND gpu='RTX 5070 Ti'
), pool AS (
 SELECT NULL AS capacity,price_usd FROM peers
 UNION ALL
 SELECT ssd_tb,price_usd FROM peers
), ranked AS (
 SELECT *,row_number() OVER(PARTITION BY capacity ORDER BY price_usd) AS pos,
 count(*) OVER(PARTITION BY capacity) AS n FROM pool
)
SELECT coalesce(capacity || ' TB peers','All peers') AS segment,capacity,n,
       round(avg(price_usd),2) AS median_usd
FROM ranked WHERE pos IN ((n+1)/2,(n+2)/2) GROUP BY capacity,n;

-- A model gets one all-peer row and one same-capacity row.
-- The list rank applies only to explicitly quoted pre-discount prices.
CREATE VIEW comparison AS
SELECT cohort,model,ssd_tb,segment,n,list_usd,price_usd AS offer_usd,
 round(list_usd-price_usd,2) AS saving_usd,median_usd AS peer_median_usd,
 round(price_usd-median_usd,2) AS gap_usd,
 round(100.0*(price_usd/median_usd-1),3) AS gap_pct,
 CASE WHEN list_usd IS NOT NULL THEN
    rank() OVER(PARTITION BY segment,list_usd IS NULL ORDER BY list_usd) END AS list_rank,
 rank() OVER(PARTITION BY segment ORDER BY price_usd) AS offer_rank,
 rank() OVER(PARTITION BY segment,cohort ORDER BY price_usd) AS brand_rank
FROM prices JOIN peer_medians ON capacity IS NULL OR capacity=ssd_tb
WHERE cohort IN ('ORIGIN PC','VENGEANCE') AND gpu='RTX 5070 Ti';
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
