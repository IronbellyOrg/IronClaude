"""Build this run's wave5_write.py from run 1's copy by exact replacements (each must match once)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "pre-issueSummary-20261226003905", "artifacts", "wave5_write.py")
text = open(SRC).read()

REPL = [
    ("TASK-WF-issueSummary-20261226-003123", "TASK-WF-issueSummary-20261226-012023"),
    ("a3bb3a2a087a8b795314da951387d4d70504ac698a6707da1e95ea5d42fa6de9",
     "525234a3984c057d63b33ac04606bd39b4460f26e8503ec0fd988bf8260e6f13"),
    ("coverage_pct_union: 0.8462", "coverage_pct_union: 0.6842"),
    ("coverage_degraded: null", "coverage_degraded: parsed-sparse"),
    ("unmapped_requirements_union: [INF-003, INF-004]",
     "unmapped_requirements_union: [INF-003, INF-004, INF-007, INF-009, INF-010, INF-011]"),
    ("best_practice_grade: 3", "best_practice_grade: 4"),
    ("40456b834703173be897d5071c8cfc491725e196a879278762e156a3df6518a2",
     "b9e211111af12006cf70a5b968a3bd63d5ad3e5f411767f6c9ed0434213081b7"),
    ("c1c7b1e6da52dbfa5aea75eea5845ad45fbb7352d40aab4c9233218e53106d09",
     "7c0d49a52aef6d36c21677eab1fb88b2a3458e76f0d50e00df7541fdda510c71"),
    ("input_tree_file_count: 39", "input_tree_file_count: 43"),
    ("citations_total: 22\ncitations_revalidated: 22", "citations_total: 33\ncitations_revalidated: 33"),
    ("finding_counts: {{blocking: 5, label_high: 0, medium: 1, note: 2}}",
     "finding_counts: {{blocking: 1, label_high: 0, medium: 2, note: 4}}"),
    ("memory_hits: 0\nmemory_misses: 2", "memory_hits: 2\nmemory_misses: 0"),
    ("cluster_agreement: 0.6573529411764706", "cluster_agreement: 0.47"),
    ('calibration_coverage: "10/10"', 'calibration_coverage: "7/7"'),
    ('(2, "2", "ok", "artifacts/tier_decision.yaml")', '(2, "2", "warn", "artifacts/tier_decision.yaml")'),
    ('"0.7": "memory miss on both files (first run for slug issue-1418)",',
     '"0.7": "memory hit on both files (written by run pre-issueSummary-20261226003905)",\n'
     '    "2": "order slip: the panel was resolved and its manifest frozen before the Tier 1 calibration and the '
     'tier decision were written; the sparse-labelling guard forces Tier 2 whatever the calibration says, '
     'so the tier is unchanged",'),
    ("21 citations checked, 1 flagged missing-file; it joined the validator's set",
     "21 citations checked, 4 flagged missing-file (3 are real repository files outside the snapshot, "
     "1 is the reviewer's own brief); all joined the validator's set"),
    ("input tree hash unchanged, 39 files", "input tree hash unchanged, 43 files"),
    ("22 of 22 citations kept", "33 of 33 citations kept"),
    ("datetime.datetime(2026, 12, 26, 0, 39, 5,", "datetime.datetime(2026, 12, 26, 1, 35, 0,"),
    ('"run_id": "pre-issueSummary-20261226003905"', '"run_id": "pre-issueSummary-20261226013500"'),
    ('"wave_durations_ms": {"wave_0": 70000, "wave_1": 160000, "wave_2": 10000, "wave_3": 500000,\n'
     '                          "wave_4": 950000, "wave_5": max(WALL - 1690000, 0), "wave_6": 0, "wave_7": 0},',
     '"wave_durations_ms": DUR,'),
    ('"calibrated_confidence_initial": 0.76', '"calibrated_confidence_initial": 0.77'),
    ('"calibration_delta": -0.04},', '"calibration_delta": -0.05},'),
    ('"citations_total": 22, "citations_revalidated": 22', '"citations_total": 33, "citations_revalidated": 33'),
    ('"calibration_delta": -0.04, "convergence_score"', '"calibration_delta": -0.05, "convergence_score"'),
    ("METRICS = {",
     "def _ms(rel):\n"
     "    return int((os.path.getmtime(os.path.join(OUT, rel)) - START.timestamp()) * 1000)\n\n\n"
     "# wave ends are the modification times of each wave's last evidence file\n"
     "_E = [0, _ms('artifacts/input-snapshot.yaml'), _ms('artifacts/t1-calibration.yaml'),\n"
     "      _ms('artifacts/tier_decision.yaml'), _ms('panel/clusters.json'),\n"
     "      _ms('adversarial/merged-verdict.yaml'), WALL]\n"
     "_E = [max(a, 0) for a in _E]\n"
     "DUR = {f'wave_{i}': max(_E[i + 1] - max(_E[:i + 1]), 0) for i in range(6)}\n"
     "DUR.update({'wave_6': 0, 'wave_7': 0})\n"
     "METRICS = {"),
]
for old, new in REPL:
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)
assert "003905" not in text.replace("pre-issueSummary-20261226003905)", ""), "run 1 id left over"
open(os.path.join(HERE, "wave5_write.py"), "w").write(text)
print("wave5_write.py written")
