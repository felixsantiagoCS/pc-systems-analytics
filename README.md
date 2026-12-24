# Gaming PC pricing and quality analysis

**Felix Santiago** · December 24, 2026 · Python, SQLite and Excel

| Project | Key finding |
|---|---|
| [ORIGIN PC and VENGEANCE pricing and benchmarks](origin-pc/README.md) | The VENGEANCE a5100 was $111.01 below CHRONOS with the same CPU, GPU, memory capacity and SSD capacity. |
| [PC failure and RMA dashboard](rma-dashboard/README.md) | Two groups each had five cooler failures. Adjusting for builds revealed a threefold difference in failure rates. |

[Source data](data) · [SQL analysis](queries.sql) · [Python tests](test_project.py) · [Test results](TEST_RESULTS.md)

Start with [the one-page brief](PC_Analytics_Project_Brief.pdf) or open [the Excel dashboard](PC_Analytics_Dashboard.xlsx). The **Comparison** sheet shows six featured desktops alongside the overall, 1 TB and 2 TB medians. **Dashboard** tracks simulated failures by build week. The workbook works offline.

## 1. How does storage change the price comparison?

All six desktops use an RTX 5070 Ti and 32 GB of DDR5. The December 24 snapshot combines three CORSAIR product pages with three ORIGIN configurations. The baseline comes from ten competing listings. The sample includes six featured systems and ten outside listings, for **16 desktops in total**.

| VENGEANCE model | Processor | Board | SSD | US price | Gap to same-capacity median |
|---|---|---|---:|---:|---:|
| [a7500](https://www.corsair.com/us/en/p/gaming-computers/cs-9050159-na/vengeance-a7500-gaming-pc-amd-ryzen-7-9800x3d-geforce-rtx-5070-ti-32gb-ddr5-1tb-m2-ssd-win11-home-cs-9050159-na) | Ryzen 7 9800X3D | X870 | 1 TB | $3,299.99 | +13.8% |
| [a5100](https://www.corsair.com/us/en/p/gaming-computers/cs-9030033-na/vengeance-a5100-gaming-pc-amd-ryzen-7-9800x3d-geforce-rtx-5070-ti-32gb-ddr5-2tb-m-2-ssd-win11-home-cs-9030033-na) | Ryzen 7 9800X3D | B850 | 2 TB | $3,599.99 | +10.8% |
| [i5200](https://www.corsair.com/us/en/p/gaming-computers/cs-9030034-na/vengeance-i5200-gaming-pc-black-satin-gray-intel-core-ultra-7-270k-plus-geforce-rtx-5070-ti-32gb-ddr5-2tb-m-2-ssd-win11-home-cs-9030034-na) | Core Ultra 7 270K Plus | Z890 | 2 TB | $3,599.99 | +10.8% |

The a7500 cost $300 less than the a5100, yet it was $400 above the median for three 1 TB listings. The a5100 and i5200 were each $350.99 above the median for seven 2 TB listings. The i5200 has a different processor. The a5100 alone matches the ORIGIN builds on CPU, GPU, memory capacity and SSD capacity.

The a5100 was $111.01 below CHRONOS, $140.01 below NEURON and $349.01 below MILLENNIUM. Board, power supply and other differences remain. Compare actual system tests and service terms before making a value claim.

### What do promotions change within ORIGIN PC?

The three ORIGIN configurations share an AMD Ryzen 7 9800X3D, RTX 5070 Ti 16 GB, Crucial Pro 32 GB DDR5-6400, ADATA LEGEND 860 2 TB system drive, CORSAIR iCUE LINK TITAN 360 RX RGB AIO (2nd Gen), RX120 RGB fans and Windows 11 Home. The case, motherboard and power supply can differ.

| Model | Board | CORSAIR PSU | List | Offer | Gap to 2 TB median |
|---|---|---|---:|---:|---:|
| [CHRONOS](https://www.originpc.com/configurator/dynamic/chronos-better/) | MSI PRO B850M-P WiFi 7 | SF 1000 W | $4,170 | $3,711 | +14.2% |
| [NEURON](https://www.originpc.com/configurator/neuron/) | MSI PRO B850-P WiFi7 | RM850e | $4,155 | $3,740 | +15.1% |
| [MILLENNIUM](https://www.originpc.com/configurator/millennium/) | MSI PRO X870E-P WiFi | RM850e | $4,437 | $3,949 | +21.5% |

NEURON led by $15 before discounts. CHRONOS received $44 more in savings and ended up $29 cheaper. **Track discounts separately from list prices** so the team can see when a promotional change alters the ranking. A $29 increase in the CHRONOS offer, holding NEURON fixed, would tie the two.

**Snapshot.** All prices are in USD before tax and shipping. CORSAIR listed a single price for each VENGEANCE SKU. Its separate list price and savings fields stay blank. ORIGIN figures are configurator subtotals observed December 24, 2026. The configurator links open defaults. For CHRONOS start from Better in Glacier White. For NEURON select AMD DDR5 and the 9800X3D. For MILLENNIUM choose Black with bottom I/O. Use the shared components above, no additional storage and no optional accessories. Pricing, hardware options and discounts can change. The original observations are in [prices.csv](data/prices.csv).

**Choice of comparison group.** The [DataCenterDisk sample](https://datacenterdisk.com/rtx-5070-ti-gaming-pc) records ten US RTX 5070 Ti listings on December 23. Each listing receives one vote. Three Skytech 2 TB rows carry separate labels because the source does not show unique model identifiers. This is a sample of listings, potentially including duplicate configurations. Missing CPU or RAM values remain blank.

- All 10 listings have a median of $3,119.99. Restricting the group to the seven 2 TB listings raises it to $3,249.
- Percentage gap = (observed price − peer median) / peer median. For CHRONOS the gap falls from 18.9% to 14.2% with storage matched. All three medians exclude both ORIGIN PC and VENGEANCE.
- CPU, cooling, component selection and service terms may vary. Collect these details and deduplicate SKUs before interpreting the gap as a difference in value.

### How do the graphics cards compare?

[ComputerBase page 4](https://www.computerbase.de/artikel/grafikkarten/nvidia-geforce-rtx-5070-ti-test.91379/seite-4) and [page 5](https://www.computerbase.de/artikel/grafikkarten/nvidia-geforce-rtx-5070-ti-test.91379/seite-5) provide seven paired native 2560 × 1440 tests. SQL matches publisher, game, resolution and mode. For each game, divide the RTX 5070 Ti average FPS by the RX 6800 XT average FPS and subtract one. The median of the seven gains is **69.7%**. Individual gains range from 45.4% to 82.6%. [Four older RX 6800 XT results from TechSpot](https://www.techspot.com/review/2144-amd-radeon-6800-xt/) remain in the database outside this comparison.

These tests cover GPUs in review systems. No FPS was measured on the personal desktop or any of the six featured systems. For a system comparison, fix the game version, scene, resolution, settings, driver version per GPU and ambient conditions. Record at least three warmed runs per system with average FPS, 1% lows and temperatures. Keep each run, report the median and calculate cost per frame only for systems with matching price and performance records.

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
python compare.py --brand vengeance --storage 1
python compare.py --brand origin --offer CHRONOS 3800 --storage 2
```

The last command temporarily changes the CHRONOS offer. NEURON moves to first place among ORIGIN builds. The stored offers stay unchanged. In Excel, try the same change in Comparison cell D7 and restore $3,711 afterward. The CHRONOS minus NEURON difference in I22 moves from −$29 to +$60.

- [build.py](build.py) loads both input CSVs, repeats the simulation, checks integrity and rewrites pc.db and the seven reports in reports/. Back up local modifications before rebuilding.
- [schema.sql](schema.sql) defines tables and views. Run [queries.sql](queries.sql) against pc.db in a SQLite client to inspect the results. The SQL report columns ending in _pct express percentages in percentage units. Display percentages use the original ratios before rounding.
- [test_project.py](test_project.py) checks the snapshot, distinct systems, stage counts, zero-event weeks, SQL medians against Python, rank changes and benchmark joins. Update snapshot expectations when refreshing the source data.
- The PDF and Excel workbook capture this release. Excel formulas respond to edits in the existing input ranges. The Python script refreshes the database and CSV reports independently. For a later snapshot, update the workbook inputs and dates separately, resize any changed ranges and reconcile against the new reports.

**AI assistance.** ChatGPT assisted with public-source research, Python and SQL implementation, spreadsheet formulas, test design and documentation. The quality simulation uses the original seed and draw order. Tests check calculations and internal consistency. They cannot verify future prices or establish hardware performance on untested systems.

