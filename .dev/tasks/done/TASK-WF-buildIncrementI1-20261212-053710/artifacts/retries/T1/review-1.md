eabd3bbb9ee60ec42ff73bf7b026cdfa100bd1ac tree=320ceff3c60273b12c97770bc8652232ac054fdb
AC marks (reviewer, verbatim summary): T1.AC1 met (error-codes.json 37 codes, vocabulary.json:240); T1.AC2 met (thresholds.json); T1.AC3 met (release-pieces.json vs issue_prepare.py:36-54, predicates.py:435-442, audit.py:69-95).
F1.1 sev=blocking trigger=B4 ac=scope at=data/tsv-schemas.json:1 anchor="columns and closed values of every run-folder TSV that I-1 writes" chk=n,n,n,y family=tsv-schema-coverage first=start origin=new: ten TSVs written by waves 1 to 4 have no schema
F1.2 sev=note trigger=none ac=scope at=data/tsv-schemas.json:61 chk=n,n,n,y(anchor failed read-back: REQ text, not plan text) family=tsv-columns-vs-REQ first=start origin=new: rulings.tsv lacks before and supersedes columns
F1.3 sev=note trigger=none ac=scope at=data/tsv-schemas.json:24 chk=n,n,n,y(anchor failed read-back) family=tsv-columns-vs-REQ first=start origin=new: carryover.tsv drops five REQ columns
F1.4 sev=note trigger=none ac=scope at=data/tsv-schemas.json:45 chk=n,n,n,y(anchor failed read-back) family=tsv-columns-vs-REQ first=start origin=new: ongoing.tsv shape differs from REQ (one row per issue, picked-up column)
F1.5 sev=note trigger=none ac=scope at=data/tsv-schemas.json:146 chk=n,n,n,y(anchor failed read-back) family=tsv-columns-vs-REQ first=start origin=new: selection.tsv and themes.tsv lack REQ columns
F1.6 sev=note trigger=none ac=scope at=data/tsv-schemas.json:367 chk=n,n,n,y(anchor failed read-back) family=stale-REQ-item first=start origin=new: qa-counts.tsv schema for a file DV10 removed
F1.7 sev=note trigger=none ac=scope at=data/qa-reads.json:3 chk=n,n,n,y(anchor failed read-back) family=qa-reads first=start origin=new: links row omits parent links and comments
F1.8 sev=note trigger=none ac=scope at=data/vocabulary.json:75 chk=n,n,n,y(anchor failed read-back) family=vocab-vs-REQ first=start origin=new: card_fields is not P's 18 fields plus three additions
