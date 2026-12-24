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
        for segment, storage, expected in [('All peers', None, (10, 3119.99)), ('2 TB peers', 2, (7, 3249))]:
            observed = self.db.execute("SELECT n,median_usd FROM peer_medians WHERE segment=?", (segment,)).fetchone()
            self.assertEqual(observed, expected)
            self.assertEqual(calculate(self.db, storage=storage)[:2], expected)

    def test_leader_changes_with_promotions(self):
        self.assertEqual(self.one("""SELECT model,list_rank,offer_rank FROM comparison
            WHERE offer_rank=1"""), ("CHRONOS", 2, 1))
        self.assertEqual(self.one("""SELECT model,list_rank,offer_rank FROM comparison
            WHERE list_rank=1"""), ("NEURON", 1, 2))
        self.assertEqual(calculate(self.db, use_list=True)[2][0][:2], ("NEURON", 4155))
        self.assertEqual(calculate(self.db, storage=2)[2][0][:3], ("CHRONOS", 3711, 462))

    def test_what_if_preserves_original_data(self):
        self.assertEqual(calculate(self.db, offers={"CHRONOS": 3800})[2][0][0], "NEURON")
        self.assertEqual(calculate(self.db)[2][0][:2], ("CHRONOS", 3711))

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

