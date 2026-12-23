f04cc53ed6235e0b8d0e984f4ecaa3d9578ad403
family unsafe-write-path (F1.1)
defect form: the skill writes a file whose name or folder is taken from the request, or writes without a link check
search command: grep -n -E -e "write (it|each|the)|Write " src/superclaude/skills/sc-decide-protocol/SKILL.md
before-output: src/superclaude/skills/sc-decide-protocol/SKILL.md:28 (request.json), :34 (rows temp file), :35 (models.jsonl), :39 (smoke results temp file), :40 (seat reply to output_path), :41 (reconciled/<id>.json), :45 (return-contract.yaml)
coupled sites: :40 writes the seat reply to output_path with no link check; :28, :35 and :45 are already guarded (run folder check, intake guard, test -e and test -L); :34 and :39 write temporary files outside output_dir
family seat-source-rule (F1.2)
defect form: a rule the skill states for a called model that the model's prompt never carries
search command: grep -n -F -e "A seat reads only" src/superclaude/skills/sc-decide-protocol/SKILL.md
before-output: src/superclaude/skills/sc-decide-protocol/SKILL.md:40
coupled sites: the reconciliation call at :41
after: 29 32 33 39 40 41 45 58  (lines that write; :40 and :41 now check links and name files safely)
after: grep -n -F -e "A seat reads only" -> no hit
