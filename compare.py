"""Compare the six featured desktops without changing the underlying quotes."""
import argparse
from contextlib import closing
from math import isfinite
from pathlib import Path
import sqlite3
from statistics import median


def calculate(db, *, storage=None, use_list=False, offers=None, brand=None):
    peers = [p for (p,) in db.execute("""
        SELECT price_usd FROM prices WHERE cohort='Peer' AND gpu='RTX 5070 Ti'
        AND (? IS NULL OR ssd_tb=?)""", (storage, storage))]
    if not peers:
        raise ValueError("No matching peer listings")
    base = median(peers)
    rows = []
    featured = db.execute("""
        SELECT model,list_usd,price_usd FROM prices
        WHERE cohort IN ('ORIGIN PC','VENGEANCE') AND gpu='RTX 5070 Ti'
        AND (? IS NULL OR ssd_tb=?) AND (? IS NULL OR cohort=?)""",
        (storage, storage, brand, brand))
    for model, full, current in featured:
        cost = full if use_list else (offers or {}).get(model, current)
        if cost is not None:
            rows.append((model, cost, round(cost - base, 2), cost / base - 1))
    return len(peers), base, sorted(rows, key=lambda r: (r[1], r[0]))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--storage", type=int, choices=[1, 2], help="Restrict both desktops and peers to this SSD capacity in TB")
    p.add_argument("--brand", choices=("origin", "vengeance"), help="Filter the featured systems")
    pricing = p.add_mutually_exclusive_group()
    pricing.add_argument("--list", action="store_true", help="Only models with explicit pre-discount quotes")
    pricing.add_argument("--offer", nargs=2, metavar=("MODEL", "USD"), help="Test one temporary offer, e.g. a5100 3499")
    args = p.parse_args()
    brand = {"origin": "ORIGIN PC", "vengeance": "VENGEANCE"}.get(args.brand)
    uri = Path(__file__).with_name("pc.db").resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        lookup = {m.lower(): (m, b, tb) for m, b, tb in db.execute(
            "SELECT model,cohort,ssd_tb FROM prices WHERE cohort<>'Peer'")}
        overrides = {}
        if args.offer:
            key, amount = args.offer
            if key.lower() not in lookup:
                p.error("Unknown model. Choose " + ", ".join(x[0] for x in lookup.values()))
            model, family, size = lookup[key.lower()]
            if (brand and brand != family) or (args.storage and args.storage != size):
                p.error("The chosen model is outside the filters")
            try:
                value = float(amount)
            except ValueError:
                p.error("Use a numeric dollar amount")
            if not isfinite(value) or round(value, 2) <= 0:
                p.error("Use a positive, finite dollar amount")
            overrides[model] = round(value, 2)
        capacities = [args.storage] if args.storage else [None, 1, 2]
        shown = 0
        for tb in capacities:
            n, base, rows = calculate(db, storage=tb, brand=brand, use_list=args.list, offers=overrides)
            if not rows:
                continue
            shown += len(rows)
            label = "Hypothetical" if overrides else "Pre-discount" if args.list else "Observed"
            group = f"{tb} TB" if tb else "All SSD sizes"
            print(f"\n{label}  |  {group}  |  {n} peer listings  |  Median ${base:,.2f}")
            print(f"{'Model':<26}{'SSD':>6}{'USD':>12}{'Gap (USD)':>13}{'Gap (%)':>10}")
            for model, cost, gap, ratio in rows:
                _, family, size = lookup[model.lower()]
                print(f"{family+' '+model:<26}{size:>3} TB{cost:>12,.2f}{gap:>+13,.2f}{ratio:>+10.1%}")
        if not shown:
            p.error("No quotes match. Only ORIGIN PC has separate pre-discount prices.")
    print("\nPeer CPU, RAM, cooling and service terms may differ.")


if __name__ == "__main__":
    main()
