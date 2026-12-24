# Validation results

**12 of 12 tests passed.** Rebuilding the SQLite database from the original inputs reproduced all seven CSV reports. Both project query files executed successfully on the rebuilt database.

Tested on December 24, 2026 with Python 3.12.16 and SQLite 3.55.0.

Run `python -m unittest -v` from the repository root to repeat these checks.

```text
test_data_integrity (test_project.PortfolioTests.test_data_integrity) ... ok
test_different_test_modes_do_not_join (test_project.PortfolioTests.test_different_test_modes_do_not_join) ... ok
test_keep_quiet_weeks (test_project.PortfolioTests.test_keep_quiet_weeks) ... ok
test_leader_changes_with_promotions (test_project.PortfolioTests.test_leader_changes_with_promotions) ... ok
test_matched_specs (test_project.PortfolioTests.test_matched_specs) ... ok
test_paired_native_games_only (test_project.PortfolioTests.test_paired_native_games_only) ... ok
test_rate_ratio (test_project.PortfolioTests.test_rate_ratio) ... ok
test_replay_queries (test_project.PortfolioTests.test_replay_queries) ... ok
test_simulated_population (test_project.PortfolioTests.test_simulated_population) ... ok
test_sql_medians_against_python (test_project.PortfolioTests.test_sql_medians_against_python) ... ok
test_stage_counts (test_project.PortfolioTests.test_stage_counts) ... ok
test_what_if_preserves_original_data (test_project.PortfolioTests.test_what_if_preserves_original_data) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.047s

OK
```

[Pricing and benchmarks](origin-pc/README.md) · [Quality dashboard](rma-dashboard/README.md) · [Test code](test_project.py)
