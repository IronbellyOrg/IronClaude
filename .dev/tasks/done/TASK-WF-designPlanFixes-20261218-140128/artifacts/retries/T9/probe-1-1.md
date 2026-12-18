7fd822e7e1730503c2a23f358b579025510cde49
family: promote-md-build-line-order (a sentence that says which lines the build script prints, and in what order)
command: grep -nE 'progress line|dispatched|ending line' src/superclaude/skills/sc-release-testing-protocol/SKILL.md src/superclaude/skills/sc-release-testing-protocol/refs/promote.md src/superclaude/skills/sc-release-testing-protocol/refs/run.md src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
before:
  src/superclaude/skills/sc-release-testing-protocol/SKILL.md:85:- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, a
  src/superclaude/skills/sc-release-testing-protocol/SKILL.md:86:- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the sta
  src/superclaude/skills/sc-release-testing-protocol/SKILL.md:107:| `TEMPLATE_BUILD` | `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit
  src/superclaude/skills/sc-release-testing-protocol/refs/promote.md:48:Step (e) of Wave 1 in `SKILL.md` starts the Coder test template build for the promoted commit, only on the `PROMOTED` line and from its `commit=` value. The bui
  src/superclaude/skills/sc-release-testing-protocol/refs/run.md:11:- A `live` row waits for the ending line of the build of the head it runs on (Wave 2 of `SKILL.md`); a row of another runner does not wait for it.
coupled sites: the SKILL.md reactions row and Wave 2 sentence say dispatched is not the end of the script (true for every case); only promote.md says it always comes first
after: 48:Step (e) of Wave 1 in `SKILL.md` star
