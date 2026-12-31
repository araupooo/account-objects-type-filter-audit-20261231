# account_objects Type-Filter Audit

Primary source: https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/account-methods/account_objects and ledger object types https://xrpl.org/docs/references/protocol/ledger-data/ledger-entry-types

account_objects returns owned ledger objects, optionally filtered by type (check, deposit_preauth, escrow, nft_offer, nft_page, offer, payment_channel, signer_list, ticket, ripple_state, did, credential, oracle, amm, mpt_issuance, mpt_holding, vault, loan_broker, loan, permissioned_domain in this model), with marker pagination and limit. OwnerCount drives owner reserve (base + OwnerCount*owner increment; script uses 1.0 + 7*0.2=2.4 as an illustrative reserve schedule, not a live network value). Objects such as escrow/check/payment_channel/offer block account deletion until resolved. Unknown type filters must error, not silently return all.

Cases: filter_offer, filter_empty_amm, unknown_type_rejected, owner_count, reserve_math, deletion_blockers_present, marker_pagination, limit_clamped. Limitations: synthetic objects, no live server. Reproduce: python3 check_objects.py
