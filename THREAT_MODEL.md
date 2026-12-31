# Threat Model

| Threat | Mitigation | Case |
|---|---|---|
| Type-filter confusion returns wrong objects | Exact type match, unknown type errors | filter_offer, unknown_type_rejected |
| Reserve underestimation | OwnerCount-based reserve math | owner_count, reserve_math |
| Deletion with blockers | Enumerate blockers before AccountDelete | deletion_blockers_present |
| Pagination truncation | Marker following, limit clamp | marker_pagination, limit_clamped |
