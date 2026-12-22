6648b1ea157bdd852c70e62aef54f406799fa1d1
family: standin-pr-checks-help
defect form: a gh stand-in answers a help probe of pr-submit's preflight with canned JSON.
command: grep -n -e 'pr checks' -e 'REAL_GH' docs/testing/release/G06-pr-git-closeout.md
before:
331:  "pr checks"*|"run list"*) echo '[]' ;;
coupled sites: A5 Part 3 (XC-cross-cutting.md) already hands the help call to the real gh (Task 10 keeps it); G01 Step 13 has no pr checks call.
after:
312:REAL_GH=$(command -v gh); export REAL_GH   # the stand-in hands only `gh pr checks ... --help` to the real gh: pr-submit's CI-wait prefl
326:case "$A" in "pr checks "*" --help"*) exec "$REAL_GH" "$@" ;; esac
333:  "pr checks"*|"run list"*) echo '[]' ;;
