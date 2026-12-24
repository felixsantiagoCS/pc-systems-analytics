"""Rebuild the two case studies offline with Python and SQLite. See README.md."""
import csv
import random
import sqlite3
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ODDS = {"GPU": .035, "RAM": .025, "SSD": .015, "Motherboard": .030, "PSU": .012, "Cooler": .022}


def simulate(db):
    """Preserve the seed, draw order and planted cooler signal in the supplied exercise."""
    rng = random.Random(42)
    start = date(2026, 9, 7)
    for sid in range(1, 501):
        week = (sid - 1) * 12 // 500
        batch = start + timedelta(weeks=week)
        db.execute("INSERT INTO systems VALUES (?,?)", (sid, batch.isoformat()))
        for part, chance in ODDS.items():
            if part == "Cooler" and 6 <= week <= 8:
                chance *= 4
            if rng.random() < chance:
                stage = "Factory test" if rng.random() < .7 else "RMA"
                db.execute("INSERT INTO failures(system_id,part,stage) VALUES(?,?,?)", (sid, part, stage))


def populate(db):
    db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
    with db:
        simulate(db)
        for table in ("prices", "benchmarks"):
            with (ROOT / "data" / (table + ".csv")).open(encoding="utf-8", newline="") as inp:
                rows = csv.reader(inp)
                fields = next(rows)
                if fields != [r[1] for r in db.execute(f"PRAGMA table_info({table})")]:
                    raise ValueError(f"Unexpected columns in {table}")
                marks = ",".join("?" for _ in fields)
                db.executemany(f"INSERT INTO {table} VALUES({marks})",
                               ([v or None for v in row] for row in rows))
    if db.execute("PRAGMA foreign_key_check").fetchall() or db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        raise ValueError("Database integrity check failed")


def export(db, folder):
    folder.mkdir(exist_ok=True)
    for view, order in {"comparison": "segment,offer_rank,model", "gpu_pairs": "gain_pct DESC",
                        "components": "rmas DESC,events DESC", "weekly": "week_no,part",
                        "cooler_check": "period", "systems": "id", "failures": "id"}.items():
        cursor = db.execute(f"SELECT * FROM {view} ORDER BY {order}")
        with (folder / (view + ".csv")).open("w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out)
            writer.writerow([v[0] for v in cursor.description])
            writer.writerows(cursor)


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as db:
        populate(db)
        export(db, ROOT / "reports")
        with closing(sqlite3.connect(ROOT / "pc.db")) as disk:
            db.backup(disk)
        for view in ("peer_medians", "cooler_check"):
            for row in db.execute(f"SELECT * FROM {view}"):
                print(*row)
        print("Updated pc.db and reports/. The Excel and PDF snapshots are separate.")

