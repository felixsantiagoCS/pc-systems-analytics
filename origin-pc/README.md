# ORIGIN PC and CORSAIR VENGEANCE pricing and benchmarks

**Felix Santiago** · Python · SQLite · Excel · December 2026

**Which configurations are closest?** The VENGEANCE a5100 and ORIGIN PC CHRONOS both have a Ryzen 7 9800X3D, RTX 5070 Ti, 32 GB of DDR5 and a 2 TB SSD. The a5100 cost **$111.01 less** on December 24, 2026. The two systems differ in their motherboards and power supplies, so the price gap alone cannot establish which one offers better performance.

[Python comparison tool](../compare.py) · [SQL queries](pricing_and_benchmarks.sql) · [Excel workbook](../PC_Analytics_Dashboard.xlsx) · [Project brief](../PC_Analytics_Project_Brief.pdf)

![Six RTX 5070 Ti desktops compared with the median selling price of listings with matching storage capacity](results.png)

## How does the comparison group affect the result?

Across all ten competing listings the median was $3,119.99. That places the 1 TB VENGEANCE a7500 only 5.8% above the group. When restricted to the three 1 TB listings, the median falls to $2,899.99 and the premium rises to **13.8%**. The a5100 costs $300 more than the a7500 but has a smaller premium of **10.8%** over its seven 2 TB peers.

| VENGEANCE model | Processor | Board | SSD | US price | Gap to same-capacity median |
|---|---|---|---:|---:|---:|
| [a7500](https://www.corsair.com/us/en/p/gaming-computers/cs-9050159-na/vengeance-a7500-gaming-pc-amd-ryzen-7-9800x3d-geforce-rtx-5070-ti-32gb-ddr5-1tb-m2-ssd-win11-home-cs-9050159-na) | Ryzen 7 9800X3D | X870 | 1 TB | $3,299.99 | +13.8% |
| [a5100](https://www.corsair.com/us/en/p/gaming-computers/cs-9030033-na/vengeance-a5100-gaming-pc-amd-ryzen-7-9800x3d-geforce-rtx-5070-ti-32gb-ddr5-2tb-m-2-ssd-win11-home-cs-9030033-na) | Ryzen 7 9800X3D | B850 | 2 TB | $3,599.99 | +10.8% |
| [i5200](https://www.corsair.com/us/en/p/gaming-computers/cs-9030034-na/vengeance-i5200-gaming-pc-black-satin-gray-intel-core-ultra-7-270k-plus-geforce-rtx-5070-ti-32gb-ddr5-2tb-m-2-ssd-win11-home-cs-9030034-na) | Core Ultra 7 270K Plus | Z890 | 2 TB | $3,599.99 | +10.8% |

The [source data](../data/prices.csv) includes the three exact CORSAIR SKUs, three ORIGIN PC configurations and ten competing RTX 5070 Ti listings. The US price snapshot excludes tax and shipping. Competitor prices were sampled December 23 and the six featured prices were observed December 24. Missing details and possible duplicate competitor listings limit the comparison. Only the ORIGIN configurators showed separate list and promotional prices.

**Recommendation.** Show the baseline sample size next to the price gap. For a buyer choosing between a5100 and CHRONOS, test frame times, fan noise and thermals under the same workload before attributing value to the hardware differences.

## Which benchmarks can be compared?

A SQL join pairs GPU tests by publisher, game, resolution and rendering mode. The seven pairs from ComputerBase use native 2560 × 1440. Four older tests lack a matching RTX 5070 Ti result and stay outside the calculation.

| Game | RX 6800 XT FPS | RTX 5070 Ti FPS | Relative gain |
|---|---:|---:|---:|
| Spider-Man 2 | 56.4 | 103.0 | 82.6% |
| God of War Ragnarök | 65.4 | 119.3 | 82.4% |
| Stalker 2 | 50.1 | 86.3 | 72.3% |
| Outcast: A New Beginning | 77.2 | 131.0 | 69.7% |
| MechWarrior 5: Clans | 41.4 | 67.3 | 62.6% |
| Space Marine 2 | 60.0 | 97.4 | 62.3% |
| Horizon Forbidden West | 71.6 | 104.1 | 45.4% |

Each game contributes one relative FPS gain. The median is **69.7%**. These are published GPU results on review hardware. Testing the complete ORIGIN PC and VENGEANCE systems would require repeating each workload under controlled conditions.

## Try a different price

From the repository root, run these commands with Python 3.9 or later.

```sh
python compare.py --brand vengeance
python compare.py --storage 2
python compare.py --list --storage 2
python compare.py --brand origin --offer CHRONOS 3800 --storage 2
```

The last command tests a hypothetical $3,800 offer. NEURON becomes the least expensive ORIGIN configuration by $60. The original data stays intact.

[Price comparisons](../reports/comparison.csv) · [Matched benchmarks](../reports/gpu_pairs.csv) · [Benchmark sources](../data/benchmarks.csv) · [Schema](../schema.sql) · [Tests](../test_project.py)

[Portfolio and methodology](../README.md) · [PC failure and RMA dashboard](../rma-dashboard/README.md)

Independent, AI-assisted portfolio study using public listings and published GPU reviews.
