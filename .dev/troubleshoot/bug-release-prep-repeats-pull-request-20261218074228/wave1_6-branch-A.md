# Wave 1.6 branch A: log-call inspection

Worker: troubleshoot-analyst (lens: observability branch A). Persisted by the parent on receipt, 2026-12-18T07:51:30Z. CONDENSED from 24 hits: the five that matter are kept; the rest are `print` rows for other Waves of the same skill and `scripts/release_prep.py` prints for other states. `degraded: false`. `captured_bytes`: null on every hit (the captured stream `stage6/run.jsonl` is 3137500 bytes, parent-measured, and belongs to the stream hit only).

```json
{
  "branch": "A",
  "query_target": "src/superclaude/skills/sc-release-prep-protocol/SKILL.md (with scripts/release_prep.py)",
  "hits": [
    {"file_path": "src/superclaude/skills/sc-release-prep-protocol/SKILL.md", "line": 80, "call_type": "print", "framework": "instruction text", "level": "n/a", "snippet": "Return contract: One line, printed last ... Above it at most three plain sentences: what was done, which pull request, what the owner does next.", "richness": "rich", "distance_to_symptom": "in_function", "captured_bytes": null},
    {"file_path": "src/superclaude/skills/sc-release-prep-protocol/SKILL.md", "line": 75, "call_type": "print", "framework": "instruction text", "level": "n/a", "snippet": "Wave 3 ... it prints no command for a person to run. The owner merges the pull request in GitHub by hand.", "richness": "rich", "distance_to_symptom": "in_function", "captured_bytes": null},
    {"file_path": "src/superclaude/skills/sc-release-prep-protocol/SKILL.md", "line": 118, "call_type": "print", "framework": "instruction text", "level": "n/a", "snippet": "Will Not Do: ... or print a command for a person to run (for the docs or for anything after the merge).", "richness": "minimal", "distance_to_symptom": "in_function", "captured_bytes": null},
    {"file_path": "src/superclaude/skills/sc-release-prep-protocol/SKILL.md", "line": 66, "call_type": "print", "framework": "instruction text", "level": "n/a", "snippet": "... and nothing is printed for the owner to run in its place.", "richness": "rich", "distance_to_symptom": "in_function", "captured_bytes": null},
    {"file_path": "scripts/release_prep.py", "line": 437, "call_type": "print", "framework": "emit() wrapper over print", "level": "n/a", "snippet": "emit(\"PREP_PR_OPEN\", f\"merge PR {num} in GitHub (the Merge commit button); prep ends here ...\", version=, base=, pr=)", "richness": "minimal", "distance_to_symptom": "caller", "captured_bytes": null}
  ],
  "degraded": false
}
```

Worker findings (data): `scripts/release_prep.py` has no match for `draft` or `gh pr ready`, so it never reads draft state and cannot produce the command; the command can only reach the closing sentences through what `/sc:pr-submit` returns. The only ban on relaying a command is SKILL.md:118 ("for the docs or for anything after the merge"); line 66 bans a command for the docs update only; line 75 says "it prints no command for a person to run". Lines 102-103 do not name a draft hold, so the skill gives no rule for it.
