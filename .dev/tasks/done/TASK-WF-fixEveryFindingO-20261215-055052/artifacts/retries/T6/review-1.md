132c9e71cfdd33f409250299a5b8f1f21f86d697
F1.1 sev=blocking trigger=B1 ac=T6.AC2 at=scripts/gen_retired_install_data.py:274-279 chk=y,n,n,n family=ac2-byte-for-byte first=A1 origin=new: write mode changed from traceback exit 1 to exit 2 (fixed: re-raise unless --check)
F2.1 sev=blocking trigger=B2 ac=T6.AC2 at=.dev/issues/1387/findings-ledger.md:15 chk=n,y,n,n family=ac2-ledger-claim first=A1 origin=fix-induced: the R-07 ledger clause said the generator exits 2 on a failed git read in every mode (fixed: only with --check)
