# Spec A for credit-rewrite.py: Part 2 line 2049 and the gap-by-sub-claim table rows of gaps 1 to 12 (lines 2187 to 2660).
# Every credit is generated from blame-credit.tsv (git blame at pin 2); see credit-rewrite.py.
def L(line, old, new):
    RULES.append(("l", line, old, new))


def G(old, new, n=None):
    RULES.append(("g", old, new, n))


RUN977 = C("core", "86-95,97-99")
RUN988 = C("core", "96")
RUN968 = C("core", "348")
CLAIM966 = C("claim", "124,127-128")
CLAIM990 = C("claim", "66-67,83,168")
CLAIM968 = C("claim", LN("claim", "#968"))
BRIEFPY = LN("briefpy", "#968")
TBRIEF = LN("tbrief", "#968")
BRIEF968 = CM(("brief", "1-9,33-35"), ("briefpy", BRIEFPY), ("tbrief", TBRIEF))
BRIEFONLY = CM(("brief", "1-9,33-35"), ("briefpy", BRIEFPY))
CLI3 = C("cli", "166,263,276")
GUARD968 = C("guard", "458-460,462")
HOOK981 = C("hooks", "190-200")
ISS967 = C("issue", LN("issue", "#967"))
ISS968 = C("issue", LN("issue", "#968"))
DESIGN = "the design pull requests S-260 and S-262"

# ---- Part 2, line 2049 (conflict note for #977 and #988)
L(2049, "Conflict note, pull request #977 (read", f"Conflict note, pull request #977 (S-259) (read")
L(2049, "so the merged pull request does change the contract and its test (`moved-cited-paths.md` credits commit `398f97689` to #977 for both paths)",
  f"so its file list names the contract and its test, and `git blame` at pin 2 gives these lines of the two files to the pull request: {CM(('core', '86-95,97-99'), ('twc', '588-597,599-601'))}")
L(2049, "a later pass credits behavior to the diff and the `git blame` map, not to the body.", "a later pass takes behavior from the diff and the `git blame` map, not from the body.")
L(2346, "need them for the clauses that credit a change to a pull request, one pull request per clause.", "need them for the clauses that tie a changed line to a pull request, one pull request per clause.")
L(2049, "Pull request #988 (same read time):", "Pull request #988 (S-263) (same read time):")
L(2049, "`modified tests/skills/test_worker_contract.py +1/-0`.",
  f"`modified tests/skills/test_worker_contract.py +1/-0`; `git blame` at pin 2 gives these lines of the two files to the pull request: {CM(('core', '96'), ('twc', '598'))}.")

# ---- gap-1
L(2187, "the line only moved by one because PR #967 added a line at :99", f"the line only moved by one because of a new line above it: {C('issue', '99')}")
L(2204, 'among them :97 (PR #968), a new line :99 "On create: check the existing issues first ... record Blocked by and Blocks relationships" (PR #967) and :102 (PR #968);',
  f'among them {C("issue", "97,102")}; {C("issue", "99")} (a new line "On create: check the existing issues first ... record Blocked by and Blocks relationships");')
L(2204, "`src/superclaude/skills/sc-issue-protocol/refs/labels.md` has hunks at :56 and :64 (PR #967);",
  f"`src/superclaude/skills/sc-issue-protocol/refs/labels.md` has hunks at :56 and :64; {C('labels', '56-61,64-65')};")
L(2204, "`src/superclaude/skills/sc-issue-protocol/refs/claim.md` has 15 hunks (PR #966 at :124 to :128, PR #968, PR #990 at :66, :67, :83, :168);",
  f"`src/superclaude/skills/sc-issue-protocol/refs/claim.md` has 15 hunks; {CLAIM966}; {CLAIM968}; {CLAIM990};")
L(2204, "add the pin 2 firings with PR #967 (issue.md :99, labels.md), PR #968 (issue.md :97, :102, claim.md), PR #966 and PR #990 (claim.md) from the blame maps, and say none sets up an issue",
  f"add the pin 2 firings from the blame map at pin 2, one pull request per clause: {C('issue', '99')}; {C('labels', '56-61,64-65')}; {C('issue', '97,102')}; {CLAIM968}; {CLAIM966}; {CLAIM990}; and say none sets up an issue")

# ---- gap-2
L(2229, "between pin 1 and pin 2 PR #968 changed `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (lines 1 to 9 and a new `[launch]` row at :33 to :35), `src/superclaude/cli/issue_pipeline/brief.py` (7 hunks) and `tests/issue_pipeline/test_brief.py` (3 hunks), so that diff no longer prints nothing;",
  f"between pin 1 and pin 2 `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (a new `[launch]` row), `src/superclaude/cli/issue_pipeline/brief.py` (7 hunks) and `tests/issue_pipeline/test_brief.py` (3 hunks) differ, and `git blame` at pin 2 gives their lines to {BRIEF968}, so that diff no longer prints nothing;")
L(2229, "the verbs added to `src/superclaude/cli/issue_pipeline/cli.py` are `handoff-create` (:166), `handoff-show` (:263) and `handoff-mark` (:276), none named `approve`;",
  f"`git blame` at pin 2 gives the verbs `handoff-create`, `handoff-show` and `handoff-mark` of `src/superclaude/cli/issue_pipeline/cli.py` to {CLI3}, none named `approve`;")
L(2229, "add PR #968 for `worker-brief.txt`, `brief.py`, `test_brief.py` and the three new verbs, keep that",
  f"add {BRIEF968}; {CLI3} for the three new verbs; keep that")

# ---- gap-3
L(2242, "(PR #968, header lines 1 to 9 replace old 1 to 7)", f"({C('brief', '1-9')}; header lines 1 to 9 replace old 1 to 7)")
L(2242, 'add "at pin 2" with `worker-brief.txt:7` to `:9` and `:33` to `:35` (PR #968), keep the baseline quote',
  f'add "at pin 2" with {C("brief", "7-9,33-35")}, keep the baseline quote')
L(2249, "the `[launch]` row of `worker-brief.txt:33` to `:35` at pin 2 is PR #968's, not #733's",
  f"the `[launch]` row of `worker-brief.txt` at pin 2 is {C('brief', '33-35')}, not #733's")
L(2251, "for information, PR #968 edited both bullets at pin 2 (`WORKER-CONTRACT.md:330` and `:279`), the false sentence itself is unchanged",
  f"for information, `git blame` at pin 2 gives both bullets to {C('core', '279,330')}, the false sentence itself is unchanged")
L(2257, "is edited by PR #968 (the sentence about",
  f"is credited by `git blame` at pin 2 to {C('core', '330')} (the sentence about")
L(2257, "and that PR #968 edited other text of the contract line (`:330`)",
  f"and that `git blame` at pin 2 credits the contract line to {C('core', '330')} for other text")
L(2263, "both are PR #968 ||".replace(" ||", ""), f"both are credited by `git blame` at pin 2 to {C('core', '279,337')}")
L(2263, "add `WORKER-CONTRACT.md:279` and `:337` (PR #968) and keep the quoted sentences", f"add {C('core', '279,337')} and keep the quoted sentences")
L(2274, "line 314 (now `:330`) is edited by PR #968 and 18 lines of Handoff duty are inserted at `:333` to `:350` (PR #968, one line `:333` by PR #966), so the trigger fired;",
  f"line 314 (now `:330`) is credited by `git blame` at pin 2 to {C('core', '330')}; the lines `:334` to `:350` (the Handoff duty and the bullets after it) are {C('core', '334-350')}; the Worker settings bullet at `:333` is {C('core', '333')}; so the trigger fired;")
L(2274, "add PR #968 (`WORKER-CONTRACT.md:330`, `:333` to `:350`), keep that",
  f"add {C('core', '330,334-350')}; {C('core', '333')}; keep that")
L(2313, "(18 lines of Handoff duty inserted at `:333` to `:350`)",
  f"(the lines `:334` to `:350` are {C('core', '334-350')}; the Worker settings bullet at `:333` is {C('core', '333')})")
L(2285, "(baseline :290; PR #965 added one sentence about `cap_reached` to the same line)",
  f"(baseline :290; the same line holds an added sentence about `cap_reached`, credited by `git blame` at pin 2 to {C('core', '323')})")
L(2287, "`:91` (run rule, PR #977)", f"`:91` (run rule, {C('core', '91')})")
L(2291, "(heading `### Run rule` at :86; lines :86 to :95 and :97 to :99 by PR #977, line :96 by PR #988) and a Run rule bullet at `:348` (PR #968);",
  f"(heading `### Run rule` at :86; {RUN977}; {RUN988}); and a Run rule bullet at `:348`: {RUN968};")
L(2291, "two of them closeouts for PR #988 and PR #977 with `verdict=not_done`",
  "two of them closeouts (7304002857 for PR #988 and 7304004120 for PR #977) with `verdict=not_done`")
L(2291, "say PR #977 put the Run rule in the contract at `:86` to `:95` and `:97` to `:99`, PR #988 put its line `:96`, PR #968 put its bullet at `:348`, the issue stays open,",
  f"say who owns the Run rule lines by `git blame` at pin 2: {RUN977}; {RUN988}; {RUN968}; the issue stays open,")
L(2292, "(rows above: lines :86 to :95 and :97 to :99 by PR #977, line :96 by PR #988, the bullet at :348 by PR #968)",
  f"(rows above: {RUN977}; {RUN988}; {RUN968})")
L(2292, "(lines :86 to :95 and :97 to :99 by PR #977, line :96 by PR #988, the bullet at :348 by PR #968) and is still not the skill",
  f"({RUN977}; {RUN988}; {RUN968}) and is still not the skill")
L(2299, "level `none` still adopts from the `claimed` entry (`WORKER-CONTRACT.md:329`); all of it is PR #968 (merge `54c4440c3ca0e366cc80448e38c91cb04aae0d74`, 2026-12-01T07:18:11Z);",
  f"level `none` still adopts from the `claimed` entry ({CP('core', '329')}); `git blame` at pin 2 gives the three verbs `handoff-create`, `handoff-show` and `handoff-mark` (13 of the 16 verbs were already at pin 1) to {CLI3}; the cited Handoff duty lines are {C('core', '334-335')}; the cited claim line is {C('claim', '133')}; the cited command line is {C('issue', '97')}; PR #968 (S-258) merged as `54c4440c3ca0e366cc80448e38c91cb04aae0d74` on 2026-12-01T07:18:11Z;")
L(2299, "give the #949 state as built in part by PR #968 and recompute", f"give the #949 state as built in part, citing {N(968)}, and recompute")
L(2303, "is new (PR #968, evidence-moved.md:589)", f"is new ({C('core', '334-346')}, evidence-moved.md:589)")
L(2304, '", PR #968, a text template and not code)', f'", {C("brief", "35")}, a text template and not code)')
L(2307, "PR #968 (merged 2026-12-01T07:18:11Z) delivers", f"{N(968)} (merged 2026-12-01T07:18:11Z) delivers")
L(2307, "(cover built in part by PR #968, #949 open)", f"(cover built in part, {N(968)}, #949 open)")
L(2310, "PR #968 is merged and the closeout", f"{N(968)} is merged and the closeout")
L(2310, "state `built` in part by PR #968 with `path:line` (`cli.py:166`, `WORKER-CONTRACT.md:334`), issue still open",
  f"state `built` in part with `path:line` ({C('cli', '166')}; {C('core', '334')}), issue still open")
L(2312, "PR #977 put the Run rule in `src/superclaude/core/WORKER-CONTRACT.md:86` to `:95` and `:97` to `:99`, PR #988 put its line `:96`, and PR #968 put its bullet at `:348`;",
  f"the Run rule lines are {RUN977}; {RUN988}; {RUN968};")
L(2312, "add the Run rule (PR #977 at `WORKER-CONTRACT.md:86` to `:95` and `:97` to `:99`, PR #988 at `:96`, PR #968 at `:348`)",
  f"add the Run rule ({RUN977}; {RUN988}; {RUN968})")
L(2314, "PR #968 added `handoff-create`, `handoff-show`, `handoff-mark` and the Handoff duty (R2.6, row 748)",
  f"`git blame` at pin 2 gives `handoff-create`, `handoff-show`, `handoff-mark` to {CLI3} and the Handoff duty to {C('core', '334-346')} (R2.6, row 748)")
L(2314, "by PR #968 with `path:line`, keep the others",
  f"with `path:line` ({C('cli', '166')}; {C('core', '334')}), keep the others")
L(2315, "is a wake-time step after the `claim-status` read (PR #968)",
  f"is a wake-time step after the `claim-status` read ({CM(('cli', '263'), ('core', '334-346'))})")
L(2317, "the file has 7 hunks from 5 pull requests between the pins (#965, #966, #968, #977, #988)",
  f"the file has 7 hunks between the pins, with five blame owners at pin 2: {N(965)}; {N(966)}; {N(968)}; {N(977)}; {N(988)}")
L(2319, "with the Handoff duty `:334` to `:346` added by PR #968;", f"with the Handoff duty at {C('core', '334-346')};")
L(2321, "(PR #965 added a `cap_reached` sentence to the same line)",
  f"(the line holds an added `cap_reached` sentence, credited by `git blame` at pin 2 to {C('core', '323')})")
L(2322, "PR #968 built a hand-off for those levels as a handoff record the coordinator reads at each wake (`handoff-create`, `WORKER-CONTRACT.md:334`);",
  f"at pin 2 there is a hand-off for those levels as a handoff record the coordinator reads at each wake ({C('cli', '166')}; {C('core', '334')});")
L(2322, "say what PR #968 built for worktree and full and what #770 still decides",
  f"say what the handoff record and the Handoff duty ({N(968)}) give for worktree and full and what #770 still decides")
L(2323, "`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:35` (PR #968);", f"{C('brief', '35')};")
L(2323, "is a list verb of handoff records (PR #968);", f"is a list verb of handoff records ({C('cli', '263')});")
L(2323, '": PR #968 merged;', f'": {N(968)} merged;')
L(2323, "add PR #968 for `worker-brief.txt:35`, `handoff-show`, and the #949 pull request;",
  f"add {C('brief', '35')}; {C('cli', '263')} for `handoff-show`; and {N(968)} for the #949 pull request;")
L(2332, "(the Run rule's sentence about an Orca inbox, PR #977)", f"(the Run rule's sentence about an Orca inbox, {C('core', '88')})")

# ---- new-source rows (credit notes)
L(2350, "credit for the Handoff duty, the `handoff-*` verbs, `worker-brief.txt` lines 1 to 9 and 33 to 35, `issue.md:97`/`:102`, the Full Submit limit, the `re-check when` of gap-1, gap-2, gap-3, gap-5",
  f"blame at pin 2: {CM(('cli', '166,263,276'), ('core', '279,334-346'), ('brief', '1-9,33-35'), ('issue', '97,102'))} (the `handoff-*` verbs, the Handoff duty and the Full Submit limit, the brief header and `[launch]` row, the command lines; used by the `re-check when` of gap-1, gap-2, gap-3, gap-5)")
L(2351, "credit for the Run rule at `WORKER-CONTRACT.md:86` to `:95`, `:97` to `:99` (gap-4 and gap-5 rows on #755)",
  f"blame at pin 2: {RUN977} (the Run rule; gap-4 and gap-5 rows on #755)")
L(2352, "credit for `WORKER-CONTRACT.md:96` (exact closeout Task title in the Run rule)",
  f"blame at pin 2: {RUN988} (exact closeout Task title in the Run rule)")
L(2353, "credit for `issue.md:99` and `refs/labels.md` lines 56 to 65 (gap-1 `re-check when`)",
  f"blame at pin 2: {CM(('issue', '99'), ('labels', '56-61,64-65'))} (gap-1 `re-check when`)")
L(2354, "credit for `refs/claim.md:66`, `:67`, `:83`, `:168` (gap-1 `re-check when`)",
  f"blame at pin 2: {CLAIM990} (gap-1 `re-check when`)")
L(2355, "credit for `refs/claim.md:124` to `:128` and `WORKER-CONTRACT.md:333` (gap-1 and gap-3 `re-check when`)",
  f"blame at pin 2: {CM(('claim', '124,127-128'), ('core', '333'))} (gap-1 and gap-3 `re-check when`)")

# ---- gap-7
L(2395, 'not `settled`" (PR #968)', f'not `settled`" ({C("core", "330,334")})')
G("(`WORKER-CONTRACT.md:330` and `:334`, PR #968):", f"({C('core', '330,334')}):", 2)
L(2399, "New pieces at pin 2: the handoff record and its verbs (issue_pipeline/cli.py:139-312, PR #968), the Handoff duty H1 to H10 (WORKER-CONTRACT.md:334-344), the Run rule (:86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968), the `enforce` subcommand (orca_worktree.py:2087-2096) and the worker-stop hook skeleton (hooks.json:191-199, PR #981);",
  f"New pieces at pin 2, one pull request per clause: the handoff record and its verbs: {C('cli', '139-312')}; the Handoff duty H1 to H10: {C('core', '334-344')}; the Run rule bullet: {RUN968}; the Run rule: {RUN977}; {RUN988}; the `enforce` subcommand: {C('orca', '2087-2096')}; the worker-stop hook skeleton: {C('hooks', '191-199')};")
G("add one sentence 'at pin 2' naming the pieces PR #968, #977, #988 and #981 added; keep the pin 1 sentence as dated.",
  f"add one sentence 'at pin 2' naming the pieces, one pull request per clause: {C('cli', '139-312')}; {C('core', '334-344')}; {RUN977}; {RUN988}; {RUN968}; {C('orca', '2087-2096')}; {C('hooks', '191-199')}; keep the pin 1 sentence as dated.", 2)
L(2404, "the coordinator starts with `worker-start` (PR #968)", f"the coordinator starts with `worker-start` ({C('core', '23')})")
G("say the claim-to-coordinator handoff (PR #968) is text a fold of the worker would touch",
  f"say the claim-to-coordinator handoff ({C('core', '330,334-350')}) is text a fold of the worker would touch", 2)

# ---- gap-9
L(2441, "docstring 4-7; PR #968)", f"docstring 4-7; {C('briefpy', BRIEFPY)})")
G("that the three files changed (PR #968), the cited lines moved", f"that the three files changed ({BRIEF968}), the cited lines moved", 2)
L(2448, "(the same replace line inside `_governed`, PR #968)", f"(the same replace line inside `_governed`, {C('briefpy', '68')})")
L(2465, "pin 2: the three files changed (PR #968); the line still goes", f"pin 2: the three files changed ({BRIEF968}); the line still goes")
G("(files changed by PR #968, line and pin test still present)", f"(files changed: {BRIEF968}; line and pin test still present)", 2)
G("and the diff stat of the premise is not empty (PR #968).", f"and the diff stat of the premise is not empty ({BRIEF968}).", 2)

# ---- gap-10
L(2480, "hooks.json has a Stop block (PR #981) and the guard changed by PR #968", f"hooks.json has a Stop block: {HOOK981}; and the guard has changed lines: {GUARD968}")
L(2480, "and the guard changed only by PR #944 Correct:", "and the draft's pin 1 guard history (named #944) Correct:")
L(2481, "the line 16 edit (PR #990) is recorded", f"the line 16 edit ({C('launch', '16')}) is recorded")
L(2482, "is in hunk `-81 +83` (PR #990);", f"is in hunk `-81 +83` ({C('claim', '83')});")
L(2483, 'not in duties` (PR #968)', f'not in duties` ({C("twc", "3925")})')
G("where it says 'the launched agent' (PR #968)", f"where it says 'the launched agent' ({C('core', '330,334')})", 2)
L(2489, "differ between 44e877319 and pin 2 (PR #968);", f"differ between 44e877319 and pin 2 ({BRIEFONLY});")
G("(both files changed by PR #968; the level none rows still have no implement row)", f"(both files changed: {BRIEFONLY}; the level none rows still have no implement row)", 2)
L(2492, "(timeout 5; PR #981);", f"(timeout 5; {HOOK981});")
G("PR #981 added a Stop block (hooks.json:190-200);", f"a Stop block is at {HOOK981};", 2)
L(2493, "changed: the guard changed again at pin 2 (PR #968);", f"changed: the guard has changed lines again at pin 2 ({GUARD968});")
G("add that PR #968 changed the guard again (three comment lines at :458-:460 and the pattern at :462);",
  f"add that the guard has changed lines again: {GUARD968} (three comment lines and the pattern);", 2)
L(2497, "one hunk at launch-prompt.md:16 (PR #990, commits 96f9ae63a, 773658fe4, b92a98f24):", f"one hunk at launch-prompt.md:16 ({C('launch', '16')}):")
G("launch-prompt.md changed at line 16 only (PR #990)", f"launch-prompt.md changed at line 16 only ({C('launch', '16')})", 2)
L(2523, "pattern with handoff-create and handoff-mark) at pin 2 (PR #968);", f"pattern with handoff-create and handoff-mark) at pin 2 ({GUARD968});")
L(2523, "the guard's change history stops at PR #944; PR #968 changed it again Correct:",
  f"the guard's change history in the draft stops at pin 1 (named #944); the guard has changed lines again at pin 2 ({GUARD968}) Correct:")
G("add PR #968's three comment lines and pattern edit after the PR #944 clause.",
  f"add the three comment lines and the pattern edit ({GUARD968}) after the pin 1 history clause.", 2)
L(2531, "are in hunks h2 (PR #968/#967) and both still hold", f"are in hunks h2 ({CM(('issue', '16'), ('skill', '17'))}) and both still hold")
L(2533, "R37 and PR #851 quotes are not moved paths", "R37 and #851 quotes are not moved paths")
L(2539, "the PR #851 history sentence is baseline-dated", "the #851 history sentence is baseline-dated")
L(2540, "the question cites PR #944 and the open #772 questions", "the question cites #944 and the open #772 questions")
L(2548, "(PR #990 rewrote that item, sentence kept at :83)", f"(the item at :83 is {C('claim', '83')}, sentence kept)")
G("(now :83, text kept, PR #990)", f"(now {C('claim', '83')}, text kept)", 2)
L(2549, "has a new Stop block at :190-:200 (PR #981);", f"has a new Stop block at {HOOK981};")
G("(Stop block :190-:200, PR #981); lines 67 and 120 are.", f"(Stop block {HOOK981}); lines 67 and 120 are.", 2)

# ---- gap-11
L(2555, "design PRs #978 and #987 name the trigger", f"design pull requests: {N(978)} names the trigger; {N(987)} names it too")
G("predates PRs #978 and #987", f"predates {DESIGN}")
G("predate PRs #978 and #987", f"predate {DESIGN}")
G("the bodies of PRs #978 and #987", f"the bodies of {DESIGN}")
L(2557, "may be answered by PR #987", f"may be answered by {N(987)}")
L(2559, "prints :24 (Never-as-worker list), :93 (Run rule, PR #977), :96 (Run rule, PR #988) and :349 (Closeout bullet of the duties, PR #968);",
  f"prints :24 (Never-as-worker list); :93 (Run rule; {C('core', '93')}); :96 (Run rule; {C('core', '96')}); and :349 (Closeout bullet of the duties; {C('core', '349')});")
L(2561, "102, 122; PRs #967 and #968)", f"102, 122; `git blame` at pin 2: {C('issue', '17,19,85,95,99')}; {C('issue', '4,16,43,45,84,87,97,102,122')})")
G("(PRs #967, #968)", f"(`git blame` at pin 2: {C('issue', '17,19,85,95,99')}; {C('issue', '4,16,43,45,84,87,97,102,122')})", 2)
G("#799, PR #683 and PR #711 are not re-compared here", "#799, #683 and #711 are not re-compared here", 2)
L(2563, "(hunk `-246 +279`, PR #968 extended the sentence)", f"(hunk `-246 +279`; the extended sentence is {C('core', '279')})")
L(2572, "PR #978 (design: coordinator route for closeout, unfinished work and cleanup, merged 2026-12-01T06:44:47Z) and PR #987 ('apply the owner's answers on closeout, unfinished work and cleanup (issue 771)', merged 2026-12-01T08:15:47Z);",
  f"{N(978)} (design: coordinator route for closeout, unfinished work and cleanup, merged 2026-12-01T06:44:47Z); {N(987)} ('apply the owner's answers on closeout, unfinished work and cleanup (issue 771)', merged 2026-12-01T08:15:47Z);")
L(2573, "'the trigger tells a merged pull request from one closed without merging (delivered in part by PR #978)' and 'the agreed post merge route is written in Issue pipeline duties (no pull request yet)'",
  '"the trigger tells a merged pull request from one closed without merging (delivered in part by PR #978)" and "the agreed post merge route is written in Issue pipeline duties (no pull request yet)"')
L(2575, "'a not done result has a named recipient and a next step (delivered in part by PR #978)'",
  '"a not done result has a named recipient and a next step (delivered in part by PR #978)"')
L(2582, "PRs #978 and #987 name issue 771", f"{DESIGN} name issue 771")
G("replaced by PRs #978 and #987 (design only)", f"replaced by {DESIGN} (design only)", 2)
G("WORKER-CONTRACT.md:86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968", f"{RUN977}; {RUN988}; {RUN968}", 2)
L(2589, "PR #987 applies 'the owner's answers' to the design;", f"{N(987)} applies 'the owner's answers' to the design;")
G("owner's answers applied by PR #987, text not read", f"owner's answers applied in {N(987)}, text not read", 2)
L(2590, "PR #987 title: 'docs(design): apply the owner's answers on closeout, unfinished work and cleanup (issue 771)'; its body says it follows PR #978 'merged before the owner's answers were applied'",
  f"{N(987)} title: 'docs(design): apply the owner's answers on closeout, unfinished work and cleanup (issue 771)'; its body says it follows {N(978)} \"merged before the owner's answers were applied\"")
G("after reading PR #987 and #771's new comments", f"after reading {N(987)} and #771's new comments", 2)
L(2592, "'a not done result has a named recipient and a next step (delivered in part by PR #978)'; PR #987 applies the owner's answers",
  f"\"a not done result has a named recipient and a next step (delivered in part by PR #978)\"; {N(987)} applies the owner's answers")
L(2592, "may be answered by PR #987", f"may be answered by {N(987)}")
G("after reading PR #987 and the new comments", f"after reading {N(987)} and the new comments", 2)
L(2593, "PR #987 applies the owner's answers on closeout, unfinished work and cleanup; whether", f"{N(987)} applies the owner's answers on closeout, unfinished work and cleanup; whether")
L(2593, "applied in PR #987", f"applied in {N(987)}")
G("read PR #987's design text before keeping", f"read the design text of {N(987)} before keeping", 2)
L(2594, "but PR #987 says the owner's answers were applied elsewhere", f"but {N(987)} says the owner's answers were applied elsewhere")
G("re-read #771's comments and PR #987 and say where", f"re-read #771's comments and {N(987)} and say where", 2)
L(2604, "Run rule :86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968", f"Run rule {RUN977}; {RUN988}; {RUN968}")
L(2605, "pull requests #978 and #987 name issue 771; WORKER-CONTRACT.md duties are :325-:359 (rewritten again by PR #968)",
  f"{DESIGN} name issue 771; WORKER-CONTRACT.md duties are :325-:359 (rewritten again: {C('core', '334-350')})")
G("(pull requests #978, #987; owner's answers applied)", f"({DESIGN}; owner's answers applied)", 2)
L(2606, "at pin 2 PR #968 rewrote the duties again (Handoff duty :334-:350, Closeout bullet :349) and PR #977 added the Run rule at :86-:95 and :97-:99, PR #988 added its line :96, and PR #968 added its bullet at :348;",
  f"at pin 2 the duties have new lines: {C('core', '334-350')} (Handoff duty, Closeout bullet at :349); {RUN977} (the Run rule); {RUN988}; {RUN968};")
L(2606, "the closing sentence lists only PR #944 as having rewritten the duties", "the closing sentence lists only #944 as having rewritten the duties")
G("add the pin 2 rewrites (PR #968, #977, #988)", f"add the pin 2 rewrites ({C('core', '334-350')}; {RUN977}; {RUN988})", 2)

# ---- gap-12
L(2618, "pin 1 -> pin 2: PR #933 lines", "pin 1 -> pin 2: #933 lines")
L(2631, "and #771's design PRs are merged;", f"and #771's design pull requests are merged;")
L(2635, "PR #965 (merged 2026-12-01T04:01:14Z) changes WORKER-CONTRACT.md at :149 (the S13 row) and at :323 (the sweep sentence on a `cap_reached` row) and tests/skills/test_worker_contract.py at :223-235 and :1286-1413 (141 added lines; blame map evidence-moved.md:1732-1747), not the L4 row (:174) or the Never line (:359); PR #981 adds a log-only Stop-hook skeleton (hooks.json:190-200)",
  f"{N(965)} (merged 2026-12-01T04:01:14Z); `git blame` at pin 2 gives these lines to it: {CM(('core', '149,323'), ('twc', '223-235,1286-1413'))} (the S13 row, the sweep sentence on a `cap_reached` row and 141 test lines; blame map evidence-moved.md:1732-1747), not the L4 row (:174) or the Never line (:359); the log-only Stop-hook skeleton is {HOOK981}")
G("by the PR #965 read (the S13 row at :149", f"by the read of {N(965)} (the S13 row at :149", 2)
G("PR #981 merged, and replace", f"{N(981)} merged; and replace", 2)
L(2639, "the sentence 'two pull requests changed the contract after the baseline'", 'the sentence "two pull requests changed the contract after the baseline"')
L(2644, "changed: PR #965 is now read; it does not touch", f"changed: {N(965)} is now read; it does not touch")
L(2658, "'the contract change of PR #965 ... is read' is now done", '"the contract change of PR #965 ... is read" is now done')
L(2590, "may be answered by PR #987 Correct:", f"may be answered by {N(987)} Correct:")
L(2591, "no code adds a merged-PR signal at pin 2 for this entry (PR #978 is design only per the closeout comment)",
  f"no code holds a merged-PR signal at pin 2 for this entry ({N(978)} is design only per the closeout comment)")
L(2635, "changed: #950's comment count and updatedAt differ; PR #965 is now read", f"changed: #950's comment count and updatedAt differ; {N(965)} is now read;")
G("say where the owner's answers are written", "say where the owner's answers are recorded", 2)
L(2639, "the contract was changed by PRs #965 (:149, :323), #966 (:333, worker settings), #968 (:23, :279, :330, :334-:350), #977 and #988 (:86-:99) as well;",
  f"the contract has lines of five pull requests, one per clause: {C('core', '149,323')}; {C('core', '333')} (worker settings); {C('core', '23,279,330,334-350')}; {RUN977}; {RUN988}; as well;")
G("add that pin 2 adds PRs #965, #966, #968, #977, #988 to the contract's change list and that none of their text grants a restart.",
  f"add that pin 2 lists five more pull requests in the contract's change list, one per clause: {N(965)}; {N(966)}; {N(968)}; {N(977)}; {N(988)}; and that none of their text grants a restart.", 2)
L(2644, "PR #965's contract hunks `-133,0 +149` (adds the S13 row at WORKER-CONTRACT.md:149) and `-307 +323` (the sweep sentence at :323) and its test hunks (tests/skills/test_worker_contract.py:223-235 and :1286-1413);",
  f"the contract hunks of {N(965)}: `-133,0 +149` (the S13 row, {C('core', '149')}) and `-307 +323` (the sweep sentence, {C('core', '323')}) and its test hunks ({C('twc', '223-235,1286-1413')});")
G("replace the PR #965 item by the read (the S13 row at :149, the sweep sentence at :323 and the tests at :223-235 and :1286-1413; not the L4 row or the Never line)",
  f"replace the item on {N(965)} by the read ({C('core', '149')}; {C('core', '323')}; {C('twc', '223-235,1286-1413')}; not the L4 row or the Never line)", 2)
L(2645, "'PR #933 changes only the contract and tests/skills/test_worker_contract.py'", '"PR #933 changes only the contract and tests/skills/test_worker_contract.py"')
L(2645, "unchanged: PR #933's file list statement", "unchanged: #933's file list statement")
L(2658, "PR #965 changes WORKER-CONTRACT.md at :149 (S13 row) and :323 (sweep sentence) and tests/skills/test_worker_contract.py at :223-235 and :1286-1413; it does not touch :174-:179 or :359",
  f"{CM(('core', '149,323'), ('twc', '223-235,1286-1413'))} (S13 row, sweep sentence and tests); no line of :174-:179 or :359 is among them")
G("drop PR #965 from the trigger list and record the read", f"drop {N(965)} from the trigger list and record the read", 2)
L(2660, "unchanged: PR #944's Never-line sentence maps to :359", "unchanged: #944's Never-line sentence maps to :359")
