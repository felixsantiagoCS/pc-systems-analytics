# Gaming PC pricing and quality analysis

**Felix Santiago** · December 24, 2026 · Python, SQLite and Excel

| Project | Key finding |
|---|---|
| [ORIGIN PC pricing and benchmark analysis](origin-pc/README.md) | A $44 difference in promotional savings moved CHRONOS ahead of NEURON. |
| [PC failure and RMA dashboard](rma-dashboard/README.md) | Two groups each had five cooler failures. Adjusting for builds revealed a threefold difference in failure rates. |

[Source data](data) · [SQL analysis](queries.sql) · [Python tests](test_project.py) · [Test results](TEST_RESULTS.md)

Start with [the one-page brief](PC_Analytics_Project_Brief.pdf) or open [the Excel dashboard](PC_Analytics_Dashboard.xlsx). The **Comparison** sheet shows offers, list prices and two peer groups. **Dashboard** tracks simulated failures by build week. The workbook works offline.

## 1. Which build leads after discounts?

The three ORIGIN configurations share an AMD Ryzen 7 9800X3D, RTX 5070 Ti 16 GB, Crucial Pro 32 GB DDR5-6400, ADATA LEGEND 860 2 TB system drive, CORSAIR iCUE LINK TITAN 360 RX RGB AIO (2nd Gen), RX120 RGB fans and Windows 11 Home. The case, motherboard and power supply can differ.

| Model | Board | CORSAIR PSU | List | Offer | Gap to 2 TB median |
|---|---|---|---:|---:|---:|
| [CHRONOS](https://www.originpc.com/configurator/dynamic/chronos-better/) | MSI PRO B850M-P WiFi 7 | SF 1000 W | $4,170 | $3,711 | +14.2% |
| [NEURON](https://www.originpc.com/configurator/neuron/) | MSI PRO B850-P WiFi7 | RM850e | $4,155 | $3,740 | +15.1% |
| [MILLENNIUM](https://www.originpc.com/configurator/millennium/) | MSI PRO X870E-P WiFi | RM850e | $4,437 | $3,949 | +21.5% |

NEURON led by $15 before discounts. CHRONOS received $44 more in savings and ended up $29 cheaper. **Track discounts separately from list prices** so the team can see when a promotional change alters the ranking. A $29 increase in the CHRONOS offer, holding NEURON fixed, would tie the two.

**Snapshot.** These are US configurator subtotals observed December 24, 2026 before tax and shipping. The links open defaults. For CHRONOS start from Better in Glacier White. For NEURON select AMD DDR5 and the 9800X3D. For MILLENNIUM choose Black with bottom I/O. Use the shared components above, no additional storage and no optional accessories. Pricing, hardware options and discounts can change. The original observations are in [prices.csv](data/prices.csv).

**Choice of comparison group.** The supplied [DataCenterDisk sample](https://datacenterdisk.com/rtx-5070-ti-gaming-pc) records ten US RTX 5070 Ti listings on December 23. Each listing receives one vote. Three Skytech 2 TB rows carry separate labels because the source does not show unique model identifiers. This is a sample of listings, potentially including duplicate configurations. Missing CPU or RAM values remain blank.

- All 10 listings have a median of $3,119.99. Restricting the group to the seven 2 TB listings raises it to $3,249.
- Gap = (ORIGIN offer − peer median) / peer median. For CHRONOS the gap falls from 18.9% to 14.2% with storage matched. Both medians exclude ORIGIN.
- CPU, cooling, component selection and service terms may vary. Collect these details and deduplicate SKUs before interpreting the gap as a difference in value.

### How do the graphics cards compare?

[ComputerBase page 4](https://www.computerbase.de/artikel/grafikkarten/nvidia-geforce-rtx-5070-ti-test.91379/seite-4) and [page 5](https://www.computerbase.de/artikel/grafikkarten/nvidia-geforce-rtx-5070-ti-test.91379/seite-5) provide seven paired native 2560 × 1440 tests. SQL matches publisher, game, resolution and mode. For each game, divide the RTX 5070 Ti average FPS by the RX 6800 XT average FPS and subtract one. The median of the seven gains is **69.7%**. Individual gains range from 45.4% to 82.6%. [Four older RX 6800 XT results from TechSpot](https://www.techspot.com/review/2144-amd-radeon-6800-xt/) remain in the database outside this comparison.

These tests cover GPUs in review systems. No FPS was measured on the personal desktop or these three ORIGIN builds. For a system comparison, fix the game version, scene, resolution, settings, driver version per GPU and ambient conditions. Record at least three warmed runs per system with average FPS, 1% lows and temperatures. Keep each run, report the median and calculate cost per frame only for systems with matching price and performance records.

## 2. Which builds deserve a quality review?

The dataset simulates 500 PCs across 12 build weeks using seed 42. For each system, six components have a chance to generate at most one incident each. The simulation assigns that incident to factory testing or return merchandise authorization (RMA). Cooler failure probability increases fourfold in weeks 7–9 by design. The observed rate increases threefold in this sample.

| Cohort | Cooler incidents | PCs built | Affected share |
|---|---:|---:|---:|
| Weeks 7–9 | 5 | 125 | 4.0% |
| Other weeks | 5 | 375 | 1.3% |

**Investigate the smaller cohort first.** Compare supplier lots, installation records and thermal test results for the five affected builds against unaffected units from the same weeks. Both cohorts have five incidents, so raw counts alone hide the signal. Week 8 peaks at 3 of 42 PCs.

The 41 factory failures and 25 RMAs represent 66 incidents on 61 distinct PCs. Four systems have more than one incident. GPUs account for 8 of 25 RMAs (32%). Compare reported GPU symptoms with factory coverage. The data use build cohorts and contain no event dates, shipment dates or confirmed causes. These findings describe only the exercise.

## Run the analysis

Python 3.9+ with SQLite 3.25+ is sufficient. No external packages or network connection are required. Download the repository or clone it and run the following commands from its root.

```sh
python build.py
python -m unittest -v
python compare.py
python compare.py --storage 2
python compare.py --list --storage 2
python compare.py --offer CHRONOS 3800 --storage 2
```

The last command temporarily changes the CHRONOS offer. NEURON moves to first place. The stored offers stay unchanged. In Excel, try the same change in Comparison cell D7 and restore $3,711 afterward. The CHRONOS minus NEURON difference in I14 moves from −$29 to +$60.

- [build.py](build.py) loads both input CSVs, repeats the simulation, checks integrity and rewrites pc.db and the seven reports in reports/. Back up local modifications before rebuilding.
- [schema.sql](schema.sql) defines tables and views. Run [queries.sql](queries.sql) against pc.db in a SQLite client to inspect the results. The SQL report columns ending in _pct use 0 to 100. Display percentages use the original ratios before rounding.
- [test_project.py](test_project.py) checks the snapshot, distinct systems, stage counts, zero-event weeks, SQL medians against Python, rank changes and benchmark joins. Update snapshot expectations when refreshing the source data.
- The PDF and Excel workbook capture this release. Excel formulas respond to edits in the existing input ranges. The Python script refreshes the database and CSV reports independently. For a later snapshot, update the workbook inputs and dates separately, resize any changed ranges and reconcile against the new reports.

**AI assistance.** ChatGPT assisted with public-source research, Python and SQL implementation, spreadsheet formulas, test design and documentation. The original simulation and its seed were preserved. Tests check calculations and internal consistency. They cannot verify future prices or establish hardware performance on untested systems.

