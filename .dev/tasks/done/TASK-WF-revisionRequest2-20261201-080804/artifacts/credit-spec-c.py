# Spec C for credit-rewrite.py: the register rows of attempt 3 (register-rows-a3.txt, one row per line, 37 rows).
# Line numbers are row numbers of that file: S-60 = 11, S-103 = 19, S-248 = 23, S-255 to S-265 = 27 to 37.
# Run with the spec A helpers (L, G, BRIEFPY, ...) already defined: run it after credit-spec-a.py in the same namespace.
BRIEFPY_ = LN("briefpy", "#968")

# S-60 (#771)
L(11, "where the owner's answers are written is UNVERIFIED (pull request #987, S-262, says it applies them to the design; its design file was not read); pull request #978 is S-260. ",
  "where the owner's answers are recorded is UNVERIFIED (pull request #987 (S-262) says it applies them to the design; its design file was not read); the design pull request that its closeout comment names is pull request #978 (S-260). ")
# S-103 (#755)
L(19, "the pull requests are S-259 (#977) and S-263 (#988);", "the pull requests are the rows S-259 and S-263;")
# S-248 (#950)
L(23, "pull request #965 is now read (lines at pin 2): it changes `WORKER-CONTRACT.md` at `:149` (the S13 row) and at `:323` (the sweep sentence that makes a `cap_reached` row a trigger for one L1 probe under S13 and never proof of a stall), and `tests/skills/test_worker_contract.py` at `:223-235` and `:1286-1413`; it changes neither the L4 row (`:174`) nor the Never line (`:359`) (`evidence-moved.md:2635`, `:1732` to `:1747`), which settles",
  f"pull request #965 (S-255) is now read (lines at pin 2): `git blame` at pin 2 gives these lines to it: {CM(('core', '149,323'), ('twc', '223-235,1286-1413'))} (the S13 row, the sweep sentence that makes a `cap_reached` row a trigger for one L1 probe under S13 and never proof of a stall, and its tests); no line of the L4 row (`src/superclaude/core/WORKER-CONTRACT.md:174`) or the Never line (`src/superclaude/core/WORKER-CONTRACT.md:359`) is among them (`evidence-moved.md:2635`, `:1732` to `:1747`), which settles")
# S-255 (#965)
L(27, "blame at pin 2: `WORKER-CONTRACT.md:149` (the S13 row) and `:323` (a sentence of the sweep paragraph), `evidence-moved.md:584` and `:586`, and `tests/skills/test_worker_contract.py:223-235` and `:1286-1413` (141 added lines), `evidence-moved.md:1732` to `:1747` and `:2635`; it does not change the L4 row (`:174`) or the Never line (`:359`);",
  f"blame at pin 2: {C('core', '149,323')} (the S13 row and a sentence of the sweep paragraph, `evidence-moved.md:584` and `:586`); {C('twc', '223-235,1286-1413')} (141 lines, `evidence-moved.md:1732` to `:1747` and `:2635`); no line of the L4 row (`src/superclaude/core/WORKER-CONTRACT.md:174`) or the Never line (`src/superclaude/core/WORKER-CONTRACT.md:359`) is among them;")
# S-256 (#966)
L(28, "blame at pin 2: `WORKER-CONTRACT.md:333` (the Worker settings bullet, `evidence-moved.md:588`); blame at pin 2 also credits it `src/superclaude/skills/sc-issue-protocol/refs/claim.md:124` and `:127` to `:128` (`evidence-moved.md:990`, `:991`); the lists credit it those lines and `WORKER-CONTRACT.md:333` (`evidence-moved.md:2355`, `:2813`);",
  f"blame at pin 2: {C('core', '333')} (the Worker settings bullet, `evidence-moved.md:588`); {C('claim', '124,127-128')} (`evidence-moved.md:990`, `:991`); the lists name these lines for it (`evidence-moved.md:2355`, `:2813`);")
# S-257 (#967)
L(29, "blame at pin 2: `src/superclaude/commands/issue.md:95` and `:99` (`evidence-moved.md:491`, `:493`); the lists credit it `src/superclaude/skills/sc-issue-protocol/refs/labels.md` lines 56 to 65 (`evidence-moved.md:2353`) and the create-mode related-issue check in `src/superclaude/commands/issue.md` and `src/superclaude/skills/sc-issue-protocol/SKILL.md`, part of the \"changed in 12 places\" correction (`evidence-moved.md:2814`);",
  f"blame at pin 2: {CM(('issue', LN('issue', '#967')), ('labels', '56-61,64-65'), ('skill', LN('skill', '#967')))} (the create-mode related-issue check in `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md` and `src/superclaude/skills/sc-issue-protocol/refs/labels.md`, part of the \"changed in 12 places\" correction; `evidence-moved.md:491`, `:493`, `:2353`, `:2814`);")
# S-258 (#968)
L(30, "blame at pin 2 on `WORKER-CONTRACT.md`: lines 23, 279, 330 and 334 to 350 except 333 (`evidence-moved.md:580`, `:585`, `:587`, `:589` to `:598`); the lists credit it the Handoff duty, the `handoff-*` verbs, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` lines 1 to 9 and 33 to 35, `src/superclaude/commands/issue.md:97` and `:102` (blame, `evidence-moved.md:492`, `:494`), the Full Submit limit (`evidence-moved.md:2350`), the handoff record, the `level` slot of the brief, the guard pattern and the claim without launch (`evidence-moved.md:2815`, `:3216`);",
  f"blame at pin 2: {C('core', '23,279,330,334-350')} (`evidence-moved.md:580`, `:585`, `:587`, `:589` to `:598`); {CM(('cli', '166,263,276'), ('brief', '1-9,33-35'), ('issue', '97,102'))} (the `handoff-*` verbs, the brief header and `[launch]` row, the command lines; `evidence-moved.md:492`, `:494`, `:2350`); {CM(('cli', '139-312'), ('briefpy', BRIEFPY_), ('guard', '458-460,462'), ('claim', '129-133'))} (the handoff record, the `level` slot of the brief, the guard pattern and the claim without launch; `evidence-moved.md:2815`, `:3216`);")
# S-259 (#977)
L(31, "blame at pin 2: `WORKER-CONTRACT.md:86` to `:95` and `:97` to `:99` (the Run rule, `evidence-moved.md:581`, `:583`);",
  f"blame at pin 2: {CM(('core', '86-95,97-99'), ('twc', '588-597,599-601'))} (the Run rule and its test, `evidence-moved.md:581`, `:583`);")
L(31, "so a later task credits behavior to the diff and the blame map, not to the body (`evidence-moved.md:2049`); the gaps 7 to 13 list also credits it the closeout mentions at `:93` and `:96`, but the blame map gives `:96` to #988 (S-263), so `:96` is credited to #988 (`evidence-moved.md:582`, `:2816`);",
  "so a later task takes behavior from the diff and the blame map, not from the body (`evidence-moved.md:2049`); the gaps 7 to 13 list names the closeout mention at `src/superclaude/core/WORKER-CONTRACT.md:93` for it, and the blame map gives the line `src/superclaude/core/WORKER-CONTRACT.md:96` to the row S-263 (`evidence-moved.md:582`, `:2816`);")
# S-261 (#981)
L(33, "the lines it adds to `src/superclaude/hooks/hooks.json`, 190 to 200 (the `Stop` entry starts at :191 and its closing bracket is :201; `evidence-moved.md:649` to `:680`, `:2635`, `:2818`);",
  f"blame at pin 2: {C('hooks', '190-200')} (the `Stop` entry starts at `src/superclaude/hooks/hooks.json:191` and its closing bracket is `src/superclaude/hooks/hooks.json:201`; `evidence-moved.md:649` to `:680`, `:2635`, `:2818`);")
# S-263 (#988)
L(35, "blame at pin 2: `WORKER-CONTRACT.md:96` (the exact closeout Task title in the Run rule, `evidence-moved.md:582`);",
  f"blame at pin 2: {CM(('core', '96'), ('twc', '598'))} (the exact closeout Task title in the Run rule and its test, `evidence-moved.md:582`);")
# S-264 (#990)
L(36, "blame at pin 2: `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 66, 67, 83 and 168 (`evidence-moved.md:986`, `:987`, `:988`, `:1006`); the lists credit it the criteria carry in that file, in `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` line 16 (`evidence-moved.md:2354`), which fires the \"refs/claim.md line 81\" trigger of gap 10 (`evidence-moved.md:2821`);",
  f"blame at pin 2: {CM(('claim', '66-67,83,168'), ('chains', '12-13,18-19'), ('launch', '16'))} (the criteria carry in those three files; `evidence-moved.md:986`, `:987`, `:988`, `:1006`, `:2354`), which fires the \"refs/claim.md line 81\" trigger of gap 10 (`evidence-moved.md:2821`);")
# S-265 (git reads at pin 2)
L(37, "the merge commit of PR #990)", "the merge commit of PR #990 (S-264))")
L(37, "The pull requests that changed these paths are S-255 to S-264 (#965, #966, #967, #968, #977, #978, #981, #987, #988, #990); pin 1 is S-253.",
  "The pull request rows are S-255 to S-264; pin 1 is S-253.")
L(37, "223 to 235 and `WORKER-CONTRACT.md` 96, 149, 174, 323 and 359.", "223 to 235 and `src/superclaude/core/WORKER-CONTRACT.md` 96, 149, 174, 323 and 359.")
