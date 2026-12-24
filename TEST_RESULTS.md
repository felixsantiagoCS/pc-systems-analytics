# Validation results

**18 of 18 tests passed.** The rebuilt database reproduced all seven CSV reports. Both project query files ran successfully. Prices, capacities, peer medians and price gaps in Excel matched the SQLite results for all six ORIGIN PC and VENGEANCE systems.

The tests check inventory, matching criteria, tied prices, missing list prices, the two storage groups, temporary price changes and quality metrics. They validate this snapshot only.

Tested on December 24, 2026 with Python 3.12.16 and SQLite 3.55.0.

Run `python -m unittest -v` from the repository root to repeat the automated checks.

```text
test_data_integrity (test_project.PortfolioTests.test_data_integrity) ... ok
test_different_test_modes_do_not_join (test_project.PortfolioTests.test_different_test_modes_do_not_join) ... ok
test_inventory_and_skus (test_project.PortfolioTests.test_inventory_and_skus) ... ok
test_keep_quiet_weeks (test_project.PortfolioTests.test_keep_quiet_weeks) ... ok
test_leader_changes_with_promotions (test_project.PortfolioTests.test_leader_changes_with_promotions) ... ok
test_matched_specs (test_project.PortfolioTests.test_matched_specs) ... ok
test_only_a5100_matches_all_four_core_specs (test_project.PortfolioTests.test_only_a5100_matches_all_four_core_specs) ... ok
test_paired_native_games_only (test_project.PortfolioTests.test_paired_native_games_only) ... ok
test_rate_ratio (test_project.PortfolioTests.test_rate_ratio) ... ok
test_replay_queries (test_project.PortfolioTests.test_replay_queries) ... ok
test_same_storage_baselines (test_project.PortfolioTests.test_same_storage_baselines) ... ok
test_simulated_population (test_project.PortfolioTests.test_simulated_population) ... ok
test_sql_medians_against_python (test_project.PortfolioTests.test_sql_medians_against_python) ... ok
test_sql_report_agrees_with_cli (test_project.PortfolioTests.test_sql_report_agrees_with_cli) ... ok
test_stage_counts (test_project.PortfolioTests.test_stage_counts) ... ok
test_ties_and_price_scenario (test_project.PortfolioTests.test_ties_and_price_scenario) ... ok
test_unquoted_list_prices_stay_missing (test_project.PortfolioTests.test_unquoted_list_prices_stay_missing) ... ok
test_what_if_preserves_original_data (test_project.PortfolioTests.test_what_if_preserves_original_data) ... ok

----------------------------------------------------------------------
Ran 18 tests in 0.097s

OK
```

[Pricing and benchmarks](origin-pc/README.md) · [Quality dashboard](rma-dashboard/README.md) · [Test code](test_project.py)
