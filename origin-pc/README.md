# ORIGIN PC pricing and benchmark analysis

**Felix Santiago** · Python · SQLite · Excel · December 2026

**Promotions flipped the price ranking.** After matching the processor, graphics card, memory, storage and cooling, CHRONOS cost $15 more than NEURON at list price and $29 less on sale. Tracking both prices makes that change visible.

[Pricing tool](../compare.py) · [SQL queries](pricing_and_benchmarks.sql) · [Excel workbook](../PC_Analytics_Dashboard.xlsx) · [Project brief](../PC_Analytics_Project_Brief.pdf)

![Three matched ORIGIN builds, their list prices, promotional offers and gaps from the median of seven competing 2 TB listings](results.png)

## How much does the comparison group matter?

The [price snapshot](../data/prices.csv) tracks three ORIGIN PC configurations and ten competing RTX 5070 Ti listings. All prices are in US dollars before taxes and shipping. ORIGIN offers were collected December 24, 2026. The other listings were sampled December 23.

| Comparison group | Listings | Median | CHRONOS gap |
|---|---:|---:|---:|
| RTX 5070 Ti | 10 | $3,119.99 | +18.9% |
| RTX 5070 Ti and 2 TB SSD | 7 | $3,249.00 | +14.2% |

Using the same storage capacity reduces the estimated price gap by 4.7 percentage points. Some listings lack details about memory, processors and service terms. The next step is to verify exact model numbers and match those features before drawing conclusions about value.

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

Each game contributes one relative FPS gain. The median is **69.7%**. These are published GPU results on review hardware. Testing the complete ORIGIN systems would require repeating each workload under controlled conditions.

## Try a different price

From the repository root, run these commands with Python 3.9 or later.

```sh
python compare.py --storage 2
python compare.py --list --storage 2
python compare.py --offer CHRONOS 3800 --storage 2
```

The last command tests a hypothetical $3,800 offer. NEURON becomes the lowest-priced configuration by $60. The original data stays intact.

[Price comparisons](../reports/comparison.csv) · [Matched benchmarks](../reports/gpu_pairs.csv) · [Benchmark sources](../data/benchmarks.csv) · [Schema](../schema.sql) · [Tests](../test_project.py)

[Portfolio and methodology](../README.md) · [PC failure and RMA dashboard](../rma-dashboard/README.md)

Independent, AI-assisted portfolio study using public listings and published GPU reviews.
