"""analyze_s.py on invented data: blocking recall counts only answer-key blocking IDs. No real ground truth is read."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
# D1: GT1-GT3 blocking of 10 items; D2: 10 items, none blocking
BLOCKING = {"D1": 3, "D2": 0}
# covered "blocking" IDs per arm and document: D1 mixes a blocking ID, a non-blocking ID, an unknown ID and a repeat
COVERED = {("z0", "D1"): ["GT1", "GT4", "GT99", "GT1"], ("s", "D1"): ["GT1", "GT2", "GT2", "GT5"],
           ("z0", "D2"): ["GT1"], ("s", "D2"): ["GT1", "GT2"]}
FOUND = {"z0": ["GT1", "GT4"], "s": ["GT1", "GT2", "GT4"]}
WRONG = {"z0": 2, "s": 1}
MATCHED = {"z0": 0, "s": 1}


def make(tmp):
    gt, sc, runs = tmp / "gt", tmp / "scoring", tmp / "runs"
    for d, nblk in BLOCKING.items():
        (gt / d).mkdir(parents=True)
        items = [{"id": f"GT{i+1}", "blocking_in_implement": i < nblk} for i in range(10)]
        (gt / d / "ground-truth.json").write_text(json.dumps({"items": items}))
    sc.mkdir()
    runs.mkdir()
    labels, k = [], 0
    for arm in ("z0", "s"):
        for d in BLOCKING:
            for r in (1, 2):
                k += 1
                label, run = f"j{k:03d}", f"sev1-{arm}-{d}-r{r}"
                labels.append(f"{label}\t{run}\t{d}\tfirst")
                (sc / label).mkdir()
                (sc / label / "score.json").write_text(json.dumps({
                    "gt_covered_any": FOUND[arm], "gt_covered_blocking": COVERED[(arm, d)], "ledger_rows_blocking": 1,
                    "blocking_rows_gt_matched": MATCHED[arm], "wrong_blockers": WRONG[arm], "ledger_rows_total": 3}))
                (runs / run).mkdir()
                (runs / run / "timing.json").write_text(json.dumps({"panel_elapsed_s": 100.0}))
    (sc / "labels.tsv").write_text("\n".join(labels) + "\n")
    return gt, sc, runs


def run(tmp):
    gt, sc, runs = make(tmp)
    out = tmp / "out"
    args = [sys.executable, "-I", str(HERE / "analyze_s.py"), "--scoring", str(sc), "--runs", str(runs), "--gt", str(gt), "--out", str(out)]
    r = subprocess.run(args, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.loads((out / "metrics.json").read_text())


def test_blocking_fraction_counts_only_answer_key_blocking_ids(tmp_path):
    arms = run(tmp_path)["arms"]
    # D1 only (D2 has no blocking defects and stays out of the mean): Z0 covers GT1 -> 1/3, S covers GT1 and GT2 -> 2/3
    assert arms["Z0"]["blocking_fraction"] == 1 / 3  # the old numerator gave 4/3
    assert arms["S"]["blocking_fraction"] == 2 / 3


def test_other_metrics_and_gates_do_not_depend_on_the_numerator(tmp_path):
    m = run(tmp_path)
    z, s = m["arms"]["Z0"], m["arms"]["S"]
    assert (z["found_fraction"], s["found_fraction"]) == (0.2, 0.3)
    assert (z["wrong_per_run"], s["wrong_per_run"]) == (2, 1)
    assert (z["matched_total"], s["matched_total"]) == (0, 4)
    assert all(g["pass"] for g in m["gates"].values()) and len(m["gates"]) == 4
    assert m["decision"] == "ADOPT-CANDIDATE: all gates pass"
