#!/bin/bash
# run-test.sh: print (plan) or run (run) the scripted steps of one release test row.
#
# Usage   : run-test.sh plan --row <id> --commit <sha> --staging <role value> [--baseline <ref>]
#           run-test.sh run  --row <id> --commit <sha> --staging <role value> [--baseline <ref>] --file <evidence file>
# Run it from the repo root of the session's folder. <id> is a group row (Gnn: its Tier A and B
# steps) or a cross-cutting row (not R1: the session reads that one from the pr-submit result block;
# not A5: its blocks are split by interactive sessions and by a Part 3 after its first expected result).
# Tier C entries (live sessions) and [PERSON] steps are not run by this script.
#
# What it reads: step_entries (common.sh) says which entries of the step file at <sha> are in scope;
#   the awk below adds the fenced blocks between each **Do:** label and its **Expected result:** label.
#   <R>, <staging>, <head> and <baseline> are filled in as docs/testing/release/README.md says.
# plan : prints the filled blocks and the entries it would not run. Runs nothing.
# run  : makes a checkout of <sha> and runs the blocks from it, one shell per tier (one shell for a
#        cross-cutting entry), each block's output and exit code in files next to the evidence file
#        (<evidence file>.out/). A group row first installs the candidate with
#        docs/testing/release/e2e-install.sh --scenario INSTALL and runs every tier with the HOME and PATH of
#        that install (both under env -i, with only HOME, PATH, LANG and TERM, so no exported token, key or
#        agent socket of the session reaches candidate code; the install script still sees the real HOME,
#        which it must measure for REAL_HOME_UNCHANGED, and refs/run.md says the throwaway HOME is no
#        sandbox); a cross-cutting row runs as written, in the session's environment (its steps
#        carry their own env -i where they need it, and C1 needs the session's gh login).
#        It writes the evidence file in the form record.sh result accepts, except that line 1 keeps
#        {{VERDICT}}: the session compares each output with the step's expected result, sets the
#        verdict and adds the FINDING lines. The script decides no verdict and exits 0 when it ran.
# Output  : plan: the plan on stdout. run: one line, RAN <id> evidence=<file> outputs=<folder>.
#           REFUSE <token>: <reason> exit 1 (not_a_runner_row bad_commit no_row no_steps need_baseline
#           no_file out_exists clone_failed install_failed, and the tokens of common.sh); usage text exit 2.
# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.

set -u -o pipefail

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# shellcheck source=common.sh
. "$SELF_DIR/common.sh"
USAGE_LINES=(
    'usage: run-test.sh plan --row <id> --commit <sha> --staging <role value> [--baseline <ref>]'
    '       run-test.sh run --row <id> --commit <sha> --staging <role value> [--baseline <ref>] --file <evidence file>'
)

GROUP=0          # 1 for a Gnn row
INSTALL_ROOT=""  # the root e2e-install.sh made for a group row

# read_blocks <dir> <headings> <ab|row>: the fenced blocks of the in-scope entries go to <dir>/<tier>-<NNN>.sh;
# one manifest line per block or entry: <BLOCK|NOTRUN|NOBLOCK|REUSE> TAB <tier> TAB <file or -> TAB <heading>
# (REUSE: an entry that has a block and also a reuse: line, whose reused steps the session runs).
read_blocks() {
    HEADS=$2 awk -v dir="$1" -v mode="$3" '
        BEGIN { n = split(ENVIRON["HEADS"], h, "\n"); for (i = 1; i <= n; i++) want[h[i]] = 1 }
        function end_entry() {
            if (cur != "" && !m) printf "NOBLOCK\t%s\t-\t%s\n", tier, cur
            else if (cur != "" && reuse) printf "REUSE\t%s\t-\t%s\n", tier, cur
            cur = ""
        }
        { line = $0; sub(/\r$/, "", line) }
        line ~ /^```/ {
            if (fence) { fence = 0; close(f); next }
            fence = 1
            if (take) { k++; m++; f = sprintf("%s/%s-%03d.sh", dir, tier, k); printf "" > f; printf "BLOCK\t%s\t%s\t%s\n", tier, f, cur }
            next
        }
        fence { if (take) print line > f; next }
        line ~ /^# / || line ~ /^## / { end_entry(); take = 0; sec = ""; next }
        line ~ /^### / { end_entry(); take = 0; sec = ""; if (line ~ /^### Tier [AB]([^A-Za-z0-9]|$)/) sec = substr(line, 10, 1); next }
        line ~ /^#### / {
            end_entry(); take = 0; m = 0; reuse = 0
            t = substr(line, 6); sub(/[ \t]+$/, "", t)
            if ((t in want) && (mode == "row" || sec != "")) {
                tier = (mode == "row") ? "row" : sec
                if (t ~ /\[NOT RUN: 16 Nov ruling\]/) printf "NOTRUN\t%s\t-\t%s\n", tier, t
                else cur = t
            }
            next
        }
        take && line ~ /^reuse:/ { reuse = 1; next }
        cur != "" && line ~ /^\*\*Do:\*\*/ { take = 1; next }
        cur != "" && line ~ /^\*\*Expected result:\*\*/ { take = 0; next }
        END { end_entry() }' <<<"$STEP_TEXT"
}

# fill_block <file>: the four placeholders of the README replaced in the block.
fill_block() {
    local t
    t=$(<"$1")
    if [[ "$t" == *'<baseline>'* && -z "$BASELINE_ARG" ]]; then
        refuse need_baseline "the steps of $ROW_ARG use <baseline>: pass --baseline <ref>"
    fi
    t=${t//'<R>'/$R}
    t=${t//'<staging>'/$STG}
    t=${t//'<head>'/$X}
    t=${t//'<baseline>'/$BASELINE_ARG}
    printf '%s\n' "$t" >"$1"
}

# prepare: X (the full sha), the step entries of the row and the filled blocks in $WORK/blocks.
prepare() {
    local cat steps heads mode path
    need_set commit staging
    [ -n "$ROW_ARG" ] || usage_error "missing --row"
    case "$ROW_ARG" in
        R1 | A5) refuse not_a_runner_row "$ROW_ARG is not run by this script: the session runs it as refs/run.md says" ;;
    esac
    origin_repo
    X=$(git rev-parse --verify --quiet "$COMMIT^{commit}" </dev/null) ||
        refuse bad_commit "this checkout does not hold the commit $COMMIT"
    cat=$(catalogue_rows) || {
        printf '%s\n' "$cat"
        exit 1
    }
    steps=$(jq -r --arg id "$ROW_ARG" '.[] | select(.id == $id) | .steps' <<<"$cat")
    [ -n "$steps" ] || refuse no_row "the catalogue has no row $ROW_ARG"
    load_steps "$steps"
    if [[ "$ROW_ARG" =~ ^G[0-9][0-9]$ ]]; then
        GROUP=1
        mode=ab
        heads=$(step_entries ab "" <<<"$STEP_TEXT" | cut -f1)
    else
        mode=row
        heads=$(step_entries row "$ROW_ARG" <<<"$STEP_TEXT" | cut -f1)
    fi
    [ -n "$heads" ] || refuse no_steps "$steps has no step of $ROW_ARG at $X"
    make_work
    mkdir "$WORK/blocks"
    read_blocks "$WORK/blocks" "$heads" "$mode" >"$WORK/manifest"
    for path in "$WORK"/blocks/*.sh; do
        [ ! -e "$path" ] || fill_block "$path"
    done
}

cmd_plan() {
    local kind tier path heading
    parse_flags "row commit staging baseline" "$@"
    prepare
    printf 'PLAN %s commit=%s\n' "$ROW_ARG" "$X"
    [ "$GROUP" = 0 ] || echo "run: first installs the candidate into a throwaway HOME (e2e-install.sh --scenario INSTALL); every tier runs with that HOME and its PATH"
    while IFS=$'\t' read -r kind tier path heading; do
        case "$kind" in
            BLOCK)
                if [ "$tier" = row ]; then printf '\n== %s\n' "$heading"; else printf '\n== Tier %s: %s\n' "$tier" "$heading"; fi
                cat "$path"
                ;;
            NOTRUN) printf '\nNOT RUN: %s (16 Nov ruling)\n' "$heading" ;;
            NOBLOCK) printf '\nNOT RUN BY THE RUNNER: %s (no fenced Do block: the session runs it)\n' "$heading" ;;
            REUSE) printf '\nNOT RUN BY THE RUNNER: %s (its reuse: part: the session runs it)\n' "$heading" ;;
        esac
    done <"$WORK/manifest"
}

# cleanup: the install root of a group row, only when it has the shape e2e-install.sh gives it.
cleanup() {
    rm -rf -- "$WORK"
    case "$INSTALL_ROOT" in
        /tmp/rt-install.????????)
            chmod -R u+rwX "$INSTALL_ROOT" 2>/dev/null
            rm -rf -- "$INSTALL_ROOT"
            ;;
    esac
}

cmd_run() {
    local out co kind tier path heading tiers t n o script rc line where
    local -a envv=()
    parse_flags "row commit staging baseline file" "$@"
    [ -n "$FILE_ARG" ] || usage_error "missing --file"
    prepare
    trap cleanup EXIT
    [ -d "$(dirname "$FILE_ARG")" ] || refuse no_file "the folder of --file does not exist"
    FILE_ARG=$(cd "$(dirname "$FILE_ARG")" && pwd)/$(basename "$FILE_ARG")
    out="$FILE_ARG.out"
    mkdir "$out" 2>/dev/null || refuse out_exists "$out exists: use another --file"

    co="$WORK/checkout"
    git clone -q --shared --no-checkout "$(git rev-parse --show-toplevel)" "$co" </dev/null >"$out/clone.out" 2>&1 &&
        git -C "$co" checkout -q --detach "$X" </dev/null >>"$out/clone.out" 2>&1 &&
        git -C "$co" remote set-url origin "$(git remote get-url origin)" ||
        refuse clone_failed "cannot make a checkout of $X (see $out/clone.out)"

    where="the session's own environment, in a checkout of the commit"
    [ "$GROUP" = 0 ] || where="a throwaway HOME with the candidate installed, in a checkout of the commit"
    {
        printf 'RESULT %s %s {{VERDICT}}\n' "$ROW_ARG" "$X"
        printf 'who: run-test.sh run, %s\n' "$where"
    } >"$WORK/head"
    if [ "$GROUP" = 1 ]; then
        # The candidate's install script and its test blocks get no exported token, key or agent socket (only HOME, PATH,
        # LANG, TERM). The install script keeps the real HOME: it measures it for REAL_HOME_UNCHANGED.
        (cd "$co" && env -i "HOME=$HOME" "PATH=$PATH" LANG=C.UTF-8 TERM=dumb bash docs/testing/release/e2e-install.sh --scenario INSTALL --candidate "$X" </dev/null) >"$out/install.out" 2>&1
        rc=$?
        INSTALL_ROOT=$(sed -n 's/^ROOT=//p' "$out/install.out" | head -n 1)
        if [ "$rc" != 0 ] || [ -z "$INSTALL_ROOT" ] || ! grep -qx 'RESULT: GREEN' "$out/install.out" || ! grep -qx 'REAL_HOME_UNCHANGED' "$out/install.out"; then
            refuse install_failed "the install of the candidate did not end GREEN with REAL_HOME_UNCHANGED and a ROOT= line (see $out/install.out)"
        fi
        t="$INSTALL_ROOT/inst"
        envv=(env -i "HOME=$t/home" "PATH=$t/home/.local/bin:$t/shims:$PATH" LANG=C.UTF-8 TERM=dumb)
        printf 'cmd: e2e-install.sh --scenario INSTALL --candidate %s (exit %s) output: %s\n' "$X" "$rc" "$out/install.out" >>"$WORK/head"
    fi

    tiers=$(awk -F'\t' '$1 == "BLOCK" && !seen[$2]++ { print $2 }' "$WORK/manifest")
    : >"$WORK/cmds"
    for t in $tiers; do
        script="$WORK/tier-$t.sh"
        : >"$script"
        n=0
        while IFS=$'\t' read -r kind tier path heading; do
            [ "$kind" = BLOCK ] && [ "$tier" = "$t" ] || continue
            n=$((n + 1))
            o="$out/$t-$(printf '%03d' "$n")"
            { printf '{\n'; cat "$path"; printf '} >%q 2>&1 </dev/null\necho $? >%q\n' "$o.out" "$o.rc"; } >>"$script"
            printf '%s\t%s\n' "$o" "$(clip "$(grep -m1 '[^[:space:]]' "$path")" | cut -c1-120)" >>"$WORK/cmds-$t"
        done <"$WORK/manifest"
        (cd "$co" && ${envv[@]+"${envv[@]}"} bash "$script" </dev/null >"$out/$t.shell.out" 2>&1)
        rc=$?
        while IFS=$'\t' read -r o line; do
            if [ -f "$o.rc" ]; then
                printf 'cmd: %s (exit %s) output: %s\n' "$line" "$(<"$o.rc")" "$o.out" >>"$WORK/cmds"
            else
                printf 'cmd: %s (not finished: the shell of tier %s ended first) output: %s\n' "$line" "$t" "$o.out" >>"$WORK/cmds"
            fi
        done <"$WORK/cmds-$t"
        printf 'cmd: the shell of tier %s (exit %s) output: %s\n' "$t" "$rc" "$out/$t.shell.out" >>"$WORK/cmds"
    done

    {
        cat "$WORK/head" "$WORK/cmds"
        while IFS=$'\t' read -r kind tier path heading; do
            case "$kind" in
                NOTRUN) printf 'not run: %s: NOT RUN: 16 Nov ruling\n' "$heading" ;;
                NOBLOCK) printf 'not run: %s: no fenced Do block, the session runs it\n' "$heading" ;;
                REUSE) printf 'not run: %s: its reuse: part, the session runs it\n' "$heading" ;;
            esac
        done <"$WORK/manifest"
    } >"$FILE_ARG"
    printf 'RAN %s evidence=%s outputs=%s\n' "$ROW_ARG" "$FILE_ARG" "$out"
}

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (plan, run)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        plan) cmd_plan "$@" ;;
        run) cmd_run "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

dispatch "$@"
