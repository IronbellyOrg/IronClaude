692711c8a33171d69799053589580e3b4a0724b6
family reader-prompt-files-not-saved
defect form: a read of a text names a reader prompt file that exists only in /tmp, not under the package artifacts
command: grep -rn "reader prompt:" .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e-reads
before-output: every map-read-<k>.md line 2 says "reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in" (read files 1 to 15, 10-aborted)
coupled sites: the ledger section "## map.md" line 11 (names the reports only); /tmp/i2e/worker-instructions.md step 4 (the instruction that writes line 2)
after: grep -rn "reader prompt:" lists, after the fix, the folder .dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts holding reader-prompt-template.md and map-fills.md (the per-read reports still point to the template with FILE and CODE; map-fills.md records the two values for reads 1 to 15)
