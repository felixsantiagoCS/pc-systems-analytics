# PC failure and RMA dashboard

**Felix Santiago** · Python · SQLite · Excel · Simulated data

**Five cooler failures occurred in each comparison group.** The first group contained 125 PCs and the second contained 375. Counting incidents alone would have missed a threefold difference in failure rates.

[Excel dashboard](../PC_Analytics_Dashboard.xlsx) · [SQL queries](failure_analysis.sql) · [Weekly results](../reports/weekly.csv) · [Project brief](../PC_Analytics_Project_Brief.pdf)

![Stacked factory and return counts by component, plus cooler failure rates over 12 build weeks. Week 8 peaks at 7.1%.](results.png)

## How many PCs had a problem?

A simulated factory built 500 PCs over 12 weeks. The database stores one row per PC and a separate row for every incident. A distinct count of system IDs prevents repeat incidents from inflating the share of affected PCs.

| Measure | Result |
|---|---:|
| Factory test failures | 41 |
| Return merchandise authorizations (RMAs) | 25 |
| Total incidents | 66 |
| Distinct affected PCs | 61 of 500 (12.2%) |
| PCs with more than one incident | 4 |

## Where should quality engineers look first?

1. **Cooler installation in weeks 7–9.** Five of 125 builds had a cooler issue. Week 8 peaked at 3 of 42. Compare installation records, lot numbers and thermal test results with unaffected units from the same weeks.
2. **GPU test coverage.** GPUs accounted for 8 of the 25 returns. Compare reported symptoms against the factory tests before changing the test plan.

The simulation deliberately increased cooler risk in weeks 7–9. The data cannot establish a real manufacturing defect or identify its cause.

## Inspect the calculation

The [weekly SQL view](../schema.sql) retains weeks with zero failures by joining every build cohort to all six components. It then counts matching incidents. The query below combines weekly counts before dividing so that bigger weeks receive the correct weight.

```sql
SELECT
    CASE WHEN week_no BETWEEN 7 AND 9 THEN 'Weeks 7-9'
         ELSE 'Other weeks' END AS period,
    SUM(events) AS cooler_issues,
    SUM(built) AS systems_built,
    ROUND(100.0 * SUM(events) / SUM(built), 2) AS affected_pct
FROM weekly
WHERE part = 'Cooler'
GROUP BY period;
```

## Reproduce the report

Run these commands from the repository root using Python 3.9 or later. The first rebuilds the database and CSV reports with seed 42. The second runs the shared tests.

```sh
python build.py
python -m unittest -v
```

[Simulation code](../build.py) · [System records](../reports/systems.csv) · [Incident records](../reports/failures.csv) · [Component totals](../reports/components.csv) · [Cooler check](../reports/cooler_check.csv)

[Portfolio and methodology](../README.md) · [ORIGIN PC and VENGEANCE pricing and benchmarks](../origin-pc/README.md)

AI-assisted portfolio exercise. All system and incident records are synthetic.
