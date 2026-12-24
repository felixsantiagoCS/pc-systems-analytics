"""Regression checks for the December 2026 snapshot and the reporting logic."""
import sqlite3
import unittest
from statistics import median
from build import ROOT, populate
from compare import calculate


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        populate(self.db)

    def one(self, query):
        return self.db.execute(query).fetchone()

    def test_replay_queries(self):
        self.db.executescript((ROOT / "queries.sql").read_text(encoding="utf-8"))

    def test_data_integrity(self):
        self.assertIsNone(self.one("PRAGMA foreign_key_check"))
        self.assertEqual(self.one("PRAGMA integrity_check"), ("ok",))
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO failures VALUES(999,501,'SSD','RMA')")

    def test_simulated_population(self):
        self.assertEqual(self.one("SELECT count(*),count(DISTINCT build_week) FROM systems"), (500, 12))
        self.assertEqual(self.one("SELECT count(*),count(DISTINCT system_id) FROM failures"), (66, 61))

    def test_stage_counts(self):
        self.assertEqual(self.one("SELECT sum(factory),sum(rmas) FROM components"), (41, 25))
        self.assertEqual(self.one("SELECT part,rmas FROM components ORDER BY rmas DESC LIMIT 1"), ("GPU", 8))

    def test_keep_quiet_weeks(self):
        self.assertEqual(self.one("SELECT count(*),sum(events),sum(built) FROM weekly"), (72, 66, 3000))
        self.assertEqual(self.one("SELECT events FROM weekly WHERE part='Cooler' AND week_no=1"), (0,))

    def test_rate_ratio(self):
        hot, rest = self.db.execute("SELECT cases,built,pct_systems FROM cooler_check ORDER BY period DESC")
        self.assertEqual(hot[:2], (5, 125))
        self.assertEqual(rest[:2], (5, 375))
        self.assertAlmostEqual(hot[2] / rest[2], 3)

    def test_matched_specs(self):
        self.assertEqual(self.one("""SELECT count(*),count(DISTINCT motherboard) FROM prices
            WHERE cohort='ORIGIN PC' AND cpu='Ryzen 7 9800X3D' AND gpu='RTX 5070 Ti'
            AND ram_gb=32 AND ssd_tb=2"""), (3, 3))

    def test_sql_medians_against_python(self):
        for segment, storage, expected in [('All peers', None, (10, 3119.99)), ('1 TB peers', 1, (3, 2899.99)), ('2 TB peers', 2, (7, 3249))]:
            observed = self.db.execute("SELECT n,median_usd FROM peer_medians WHERE segment=?", (segment,)).fetchone()
            self.assertEqual(observed, expected)
            self.assertEqual(calculate(self.db, storage=storage)[:2], expected)

    def test_leader_changes_with_promotions(self):
        self.assertEqual(self.one("""SELECT model,list_rank,brand_rank FROM comparison
            WHERE cohort='ORIGIN PC' AND brand_rank=1"""), ("CHRONOS", 2, 1))
        self.assertEqual(self.one("""SELECT model,list_rank,brand_rank FROM comparison
            WHERE list_rank=1"""), ("NEURON", 1, 2))
        self.assertEqual(calculate(self.db, use_list=True)[2][0][:2], ("NEURON", 4155))
        self.assertEqual(calculate(self.db, storage=2, brand='ORIGIN PC')[2][0][:3], ("CHRONOS", 3711, 462))

    def test_what_if_preserves_original_data(self):
        self.assertEqual(calculate(self.db, brand='ORIGIN PC', offers={"CHRONOS": 3800})[2][0][0], "NEURON")
        self.assertEqual(calculate(self.db, brand='ORIGIN PC')[2][0][:2], ("CHRONOS", 3711))

    def test_inventory_and_skus(self):
        self.assertEqual(self.one("SELECT count(*),count(sku) FROM prices"), (16, 3))
        self.assertEqual(self.one("""SELECT count(DISTINCT sku),count(DISTINCT cpu) FROM prices
             WHERE cohort='VENGEANCE' AND gpu='RTX 5070 Ti' AND ram_gb=32"""), (3, 2))

    def test_only_a5100_matches_all_four_core_specs(self):
        self.assertEqual(self.one("""SELECT count(*),min(v.model),round(min(o.price_usd-v.price_usd),2)
            FROM prices v JOIN prices o USING(cpu,gpu,ram_gb,ssd_tb)
            WHERE v.cohort='VENGEANCE' AND o.cohort='ORIGIN PC'"""), (3,'a5100',111.01))

    def test_same_storage_baselines(self):
        rows = self.db.execute("""SELECT model,n,gap_usd FROM comparison
            WHERE cohort='VENGEANCE' AND segment <> 'All peers' ORDER BY model""").fetchall()
        self.assertEqual(rows, [('a5100',7,350.99), ('a7500',3,400), ('i5200',7,350.99)])
        self.assertEqual(self.one("SELECT count(*) FROM comparison"), (12,))

    def test_unquoted_list_prices_stay_missing(self):
        self.assertEqual(self.one("""SELECT count(list_usd),count(list_rank),count(saving_usd)
            FROM comparison WHERE cohort='VENGEANCE'"""), (0,0,0))
        self.assertEqual(calculate(self.db, brand='VENGEANCE', use_list=True)[2], [])

    def test_ties_and_price_scenario(self):
        self.assertEqual(self.one("""SELECT count(*) FROM comparison
            WHERE segment='2 TB peers' AND offer_rank=1"""), (2,))
        self.assertEqual(calculate(self.db, storage=2, offers={'i5200':3499})[2][0][:3], ('i5200',3499,250))
        self.assertEqual(calculate(self.db, storage=1)[2][0][:3], ('a7500',3299.99,400))

    def test_sql_report_agrees_with_cli(self):
        for capacity in (None,1,2):
            _,_,data = calculate(self.db, storage=capacity)
            group = f"{capacity} TB peers" if capacity else "All peers"
            report = self.db.execute("""SELECT model,offer_usd,gap_usd,gap_pct FROM comparison
                WHERE segment=? ORDER BY offer_usd,model""", (group,)).fetchall()
            self.assertEqual(report,[(m,p,g,round(100*r,3)) for m,p,g,r in data])

    def test_paired_native_games_only(self):
        rows = self.db.execute("SELECT rtx5070ti_fps/rx6800xt_fps-1 FROM gpu_pairs").fetchall()
        self.assertEqual(len(rows), 7)
        self.assertAlmostEqual(round(100*median(r[0] for r in rows),1), 69.7)
        self.assertEqual(self.one("SELECT count(*) FROM benchmarks"), (18,))

    def test_different_test_modes_do_not_join(self):
        self.db.execute("UPDATE benchmarks SET mode='unmatched' WHERE game='Spider-Man 2' AND gpu='RTX 5070 Ti'")
        self.assertEqual(self.one("SELECT count(*) FROM gpu_pairs"), (6,))


if __name__ == "__main__":
    unittest.main()

