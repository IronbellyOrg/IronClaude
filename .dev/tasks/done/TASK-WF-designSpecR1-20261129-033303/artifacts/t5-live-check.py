import json, sys, collections
from pathlib import Path
sys.path.insert(0, ".dev/estimation")
from tools import records
policy = json.loads(Path(".dev/estimation/policy.json").read_text())
E = Path(".dev/estimation")
FLAG = "complexity-field-not-proven-at-create"
for repo, folder, listfile in (("IronbellyOrg/IronClaude", E/"dataset/pending/raw/IronbellyOrg__IronClaude", E/"dataset/pending/survey.json"),
                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json"),
                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json")):
    survey = json.loads(listfile.read_text())
    nums = [r for r in survey["repositories"] if r["repository"] == repo][0].get("claim_issue_numbers")
    out = records.build(repo, folder, nums, policy, summary_dir=".dev/issues" if repo.endswith("IronClaude") else None)
    recs = out["records"]
    flags = collections.Counter(f for r in recs for f in r["quality_flags"])
    reasons = collections.Counter((e["kind"], e["reason"]) for e in out["ledger"])
    proven = [r["issue_number"] for r in recs if r["create_time_complexity"] is not None]
    unproven = [r["issue_number"] for r in recs if FLAG in r["quality_flags"]]
    print(repo, out["report"], dict(flags), dict(reasons), dict(collections.Counter(r["end_kind"] for r in recs)))
    print("  create_time_complexity proven:", len(proven), "unproven (value present but not proven at create):", len(unproven))
    if repo.endswith("IronClaude"):
        want = {289, 290, 352, 393, 571, 676, 698, 517}
        print("  review's 7 + #517 now null with flag:", sorted(want & set(unproven)), "missing from the unproven set:", sorted(want - set(unproven) - {r["issue_number"] for r in recs if r["issue_number"] not in {x["issue_number"] for x in recs}}))
        print("  proven issue numbers:", proven)
