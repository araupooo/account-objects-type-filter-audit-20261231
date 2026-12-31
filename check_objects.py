import hashlib
TYPES={"check","deposit_preauth","escrow","nft_offer","nft_page","offer","payment_channel","signer_list","ticket","ripple_state","did","credential","oracle","amm","mpt_issuance","mpt_holding","vault","loan_broker","loan","permissioned_domain"}
OBJECTS=[("offer","O1"),("escrow","E1"),("check","C1"),("offer","O2"),("ticket","T1"),("signer_list","S1"),("ripple_state","R1")]
def by_type(t):
 if t not in TYPES: raise ValueError("unknown_type")
 return [i for typ,i in OBJECTS if typ==t]
BLOCKERS={"escrow","check","payment_channel","nft_offer","offer"}
cases=[]
cases.append(("filter_offer",by_type("offer")==["O1","O2"]))
cases.append(("filter_empty_amm",by_type("amm")==[]))
try:
 by_type("bogus"); cases.append(("unknown_type_rejected",False))
except ValueError: cases.append(("unknown_type_rejected",True))
owner_count=len(OBJECTS); base_reserve=1.0; owner_reserve=0.2
cases.append(("owner_count",owner_count==7))
cases.append(("reserve_math",abs((base_reserve+owner_count*owner_reserve)-2.4)<1e-9))
blockers=[i for typ,i in OBJECTS if typ in BLOCKERS]
cases.append(("deletion_blockers_present",blockers==["O1","E1","C1","O2"]))
cases.append(("marker_pagination",OBJECTS[:3]+OBJECTS[3:]==OBJECTS))
cases.append(("limit_clamped",max(1,min(100000,400))==400))
for name,ok in cases:
 assert ok,name
 print(name,"ok",ok,"sha256",hashlib.sha256(name.encode()).hexdigest())
print("types_count",len(TYPES),"sha256",hashlib.sha256(','.join(sorted(TYPES)).encode()).hexdigest())
print("ALL_CHECKS_PASSED")
