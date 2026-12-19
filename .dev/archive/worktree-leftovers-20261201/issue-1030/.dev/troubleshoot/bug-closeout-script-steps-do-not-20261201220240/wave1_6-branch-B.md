# Wave 1.6 Branch B (log-config inspection; worker data, parent-condensed)

```json
{
  "branch": "B",
  "query_target": "verbosity controls for settle.sh and how the SKILL consumes stdout and stderr",
  "hits": [
    {"config_path": "TMPDIR", "config_type": "env_var", "framework": "bash", "effective_level": "not a log switch; moves scratch dirs only", "location": "src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:104 (also :947)"},
    {"config_path": "settle.sh shell options", "config_type": "file", "framework": "bash", "effective_level": "no set -e, no set -x; no trace output", "location": "src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:39"},
    {"config_path": "stderr suppression of gh/orca/jq/superclaude calls", "config_type": "file", "framework": "bash", "effective_level": "effectively silent: external stderr discarded with 2>/dev/null; failures mapped to a why token", "location": "settle.sh:273,763,953-967,1202,1209,1217 and about 40 more"},
    {"config_path": "SKILL stdout/stderr contract", "config_type": "file", "framework": "bash", "effective_level": "caller reads exactly one stdout line; detail goes to stderr and is not parsed", "location": "src/superclaude/skills/sc-closeout-protocol/refs/settle.md:18"},
    {"config_path": "PROVENANCE.md note", "config_type": "file", "framework": "bash", "effective_level": "no set -e so the one stdout line always prints", "location": "src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md:70"},
    {"config_path": "tests harness", "config_type": "pipeline_config", "framework": "bash", "effective_level": "runs the real settle.sh; stderr capture not read (unobserved)", "location": "tests/skills/test_closeout_protocol.py:38"}
  ],
  "reachability_verdicts": [
    {"file_path": "settle.sh", "line": 62, "verdict": "reaches_sink"},
    {"file_path": "settle.sh", "line": 287, "verdict": "reaches_sink"},
    {"file_path": "settle.sh", "line": 1195, "verdict": "reaches_sink"},
    {"file_path": "settle.sh", "line": 1232, "verdict": "reaches_sink"}
  ],
  "degraded": false
}
```

Worker notes: no DEBUG/VERBOSE/LOG_* switch exists in settle.sh; the stdout status line is the only structured signal; gh/orca error text is discarded, so a hand run on an unmerged PR shows only the status line.
