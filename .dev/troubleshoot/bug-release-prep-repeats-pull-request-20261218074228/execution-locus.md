# Execution-locus card

Generated: 2026-12-18T07:42:28Z (re-derived this run)

- PRINT-SITE: closing sentences of the nested `claude -p "/sc:release-prep 6.5.0"` run on the scratch repository `clayphi/ic-scratch-1374-prep-test`, stream `.dev/issues/1374/stage6/run.jsonl` (issue 1448 text: "mark it ready with `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test` and merge it by hand")
- RUN-SITE: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:80` (the Return contract that tells the model to write at most three sentences) @ the model session that runs the installed prep skill. The command text itself is produced upstream by `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:135-140` and `:297-309` @ the pr-submit run nested inside prep Wave 3.
- SAME-ENV: no (the failing run executed in a nested model session with an isolated HOME on a scratch repository; this checkout only holds the text)
- OBSERVE-VIA: artifact-file (the stream `run.jsonl`, `stage6-record.md` and `defect-description.md` of the issue 1374 worktree; no live re-run is possible or wanted)

runs-in label for every card: `nested-model-session:isolated-HOME:scratch-repo`

Arms: one failing arm only (no matrix, no passing arm named), so no CONTROL-PROOF line applies.
