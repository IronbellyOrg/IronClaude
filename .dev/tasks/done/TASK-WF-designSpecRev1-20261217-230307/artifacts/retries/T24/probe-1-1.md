48dfe46a9f78b6c9e13e948c056d605d900992ec
family: writer-path
defect form: a document cell names a writer function or path of the decision ledger that the live code does not use for that writer
command: grep -n -o -E "decision_store\.append|through `append`|ForwardReader" docs (all files)
before-output (reviewed tree 6912a469e987519f3aa525f9e1e5256afbbc0858):
docs/developer-guide/sweep-engine.md:82:decision_store.append
docs/developer-guide/sweep-engine.md:82:ForwardReader
docs/developer-guide/sweep-engine.md:87:ForwardReader
coupled sites: docs/developer-guide/sweep-engine.md:82 (the claim), docs/developer-guide/sweep-engine.md:87 (the cursor row, which says `ForwardReader._save` writes the cursor: correct per decision_ingest.py), docs/developer-guide/sweep-engine.md:83 (the Coordinator.jsonl writers), src/superclaude/cli/asks/decision_ingest.py:856-894 and :301 (the live code)
