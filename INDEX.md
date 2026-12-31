# Claim-to-Evidence Index

| Claim | Source | Case | Log line |
|---|---|---|---|
| Type filter exact | xrpl.org account_objects | filter_offer, filter_empty_amm | logs/run.log lines 1-2 |
| Unknown type rejected | REPORT.md | unknown_type_rejected | line 3 |
| OwnerCount/reserve | REPORT.md | owner_count, reserve_math | lines 4-5 |
| Deletion blockers | REPORT.md | deletion_blockers_present | line 6 |
| Pagination/limit | xrpl.org account_objects | marker_pagination, limit_clamped | lines 7-8 |

ALL_CHECKS_PASSED line 10. Reproduce: python3 check_objects.py
