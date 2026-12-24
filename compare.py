"""Compare snapshot prices under different peer filters without modifying pc.db."""
import argparse
from pathlib import Path
import sqlite3
from statistics import median
from contextlib import closing


def calculate(db, *, storage=None, use_list=False, offers=None):
    quotes = db.execute("SELECT model,ssd_tb,price_usd FROM prices WHERE cohort='Peer' AND gpu='RTX 5070 Ti'")
    peers = [price for _, capacity, price in quotes if storage is None or capacity == storage]
    if not peers:
        raise ValueError("No matching listings")
    base = median(peers)
    rows = []
    for model, full, promo in db.execute("SELECT model,list_usd,price_usd FROM prices WHERE cohort='ORIGIN PC'"):
        cost = full if use_list else (offers or {}).get(model, promo)
        rows.append((model, cost, cost - base, (cost / base - 1)))
    return len(peers), base, sorted(rows, key=lambda r: (r[1], r[0]))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--storage", type=int, choices=[1, 2], help="Limit peer listings to this many TB")
    pricing = p.add_mutually_exclusive_group()
    pricing.add_argument("--list", action="store_true", help="Use ORIGIN pre-discount prices")
    pricing.add_argument("--offer", nargs=2, metavar=("MODEL", "USD"), help="Try one hypothetical offer")
    args = p.parse_args()
    prices = {}
    if args.offer:
        model, amount = args.offer
        try:
            price = float(amount)
        except ValueError:
            p.error("Specify an amount in USD")
        if model.upper() not in {"CHRONOS", "NEURON", "MILLENNIUM"} or not 0 < price < float("inf"):
            p.error("Choose CHRONOS, NEURON or MILLENNIUM and a positive finite amount")
        prices[model.upper()] = price
    db_uri = Path(__file__).with_name("pc.db").resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(db_uri, uri=True)) as db:
        n, midpoint, result = calculate(db, storage=args.storage, use_list=args.list, offers=prices)
    label = "Hypothetical offer" if prices else "List prices" if args.list else "Promotional prices"
    print(f"{label}  |  {n} peer listings  |  Median ${midpoint:,.2f}")
    print(f"{'ORIGIN PC':<16}{'USD':>11}{'Gap (USD)':>14}{'Gap (%)':>12}")
    for model, cost, gap, ratio in result:
        print(f"{model:<16}{cost:>11,.2f}{gap:>+14,.2f}{ratio:>+12.1%}")
    print("Peer CPU, RAM, cooling and support terms may vary.")


if __name__ == "__main__":
    main()

