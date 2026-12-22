#!/usr/bin/env bash
# PreToolUse(Bash) detached-background gate (IronbellyOrg/IronClaude issue #1599, WC-10).
#
# Blocks a Bash tool call that sets run_in_background to true and also puts its
# job behind a lone `&` (for example `nohup cmd > out.log 2>&1 &`). The tracked
# background task is then the shell that returns at once, so it reports "done"
# while the real job runs unwatched. The fix the message gives: make the long
# command itself the background task. Applies to subagent Bash calls too,
# because PreToolUse hooks fire inside subagents.
#
# Decision contract (same as block-bare-python.sh):
#   allow -> exit 0; block -> one two-line message on stderr + exit 2; never
#   exit 1. Fail open (exit 0): jq or awk missing, input not valid JSON, tool is
#   not Bash, no or empty tool_input.command, run_in_background not the boolean
#   true, or any scanner error. The hook blocks only when the scanner
#   positively reports a lone `&`. It reads only the tool JSON on standard
#   input, no session, dispatch or Run id.
#
# How a command is read: jq extracts tool_input.command and pipes it, on
# stdin, to one small stateful awk scanner (never through awk -v or the
# environment, which mangle backslashes). A lone `&` is an unquoted, unescaped
# `&` that is not `&&`, is not followed by `>` (`&>`, `&>>`) and is not
# preceded by `>`, `<` or `|` (so `2>&1`, `>&2`, `<&0` and `|&` are not lone).
# The scanner tracks single quotes, double quotes with backslash escapes,
# $'...', an unquoted backslash escape (a backslash-newline joins lines) and a
# `#` that starts a word (a comment to the end of the line). Text inside `((...))`
# and `$((...))` is arithmetic: a bitwise `&` there is not a job, and arithmetic
# that never closes makes the scanner allow the call, because it cannot tell.
#
# A command that also has `wait` as the first word of a simple command (at the
# start, or after a newline, `;`, `&`, `&&`, `||`, `|`, `(`, `{` or a shell
# keyword such as `if`, `then`, `do` or `while`) is allowed: its jobs are
# joined, not detached.
#
# Known ceilings:
#   - shortcut: heredoc bodies and command-substitution bodies are scanned as
#     ordinary text, so a lone `&` inside one is a false block, upgrade when
#     such a false block is reported.
#   - shortcut: a `wait` command word anywhere in the command exempts the whole
#     command, also a `wait` that comes before the `&`, upgrade when a command
#     that waits for one job and detaches another has to be blocked.
#   - shortcut: every `((` opens arithmetic, so a nested subshell written without
#     a space (`((a) & b)`) is read as arithmetic and its `&` is allowed, and an
#     unquoted `let x=a&b` is read as a lone `&`, upgrade when either has to be
#     told apart.
#   - shortcut: a command run through `bash -c` or `eval` is not scanned,
#     upgrade when such a detached job has to be blocked.

set -u

if ! command -v jq >/dev/null 2>&1; then
    echo "block-detached-background: jq not found; allowing the command (fail open)." >&2
    exit 0
fi
if ! command -v awk >/dev/null 2>&1; then
    echo "block-detached-background: awk not found; allowing the command (fail open)." >&2
    exit 0
fi

read -r -d '' SCANNER <<'AWK'
function endword() {
    if (inw) {
        if (!qd && cmdpos && w == "wait") waitseen = 1
        # a shell keyword in command position leaves the next word in command position
        cmdpos = (!qd && cmdpos && (w == "{" || w == "!" || w == "if" || w == "then" || w == "elif" || \
            w == "else" || w == "do" || w == "while" || w == "until")) ? 1 : 0
    }
    inw = 0; qd = 0; w = ""
}
function sepc() { endword(); cmdpos = 1 }
{ t = t $0 "\n" }
END {
    n = length(t); pc = ""; mode = ""; cmdpos = 1; inw = 0; qd = 0; w = ""
    lone = 0; waitseen = 0; arith = 0
    for (i = 1; i <= n; i++) {
        c = substr(t, i, 1)
        # inside ((...)) or $((...)): a bitwise & is not a job; only count the parentheses
        if (arith > 0) {
            if (c == "(") arith++; else if (c == ")") arith--
            if (arith == 0) { cmdpos = 0; pc = ")" }
            continue
        }
        if (mode == "sq") { if (c == "\047") mode = ""; continue }
        if (mode == "dq") { if (c == "\\") i++; else if (c == "\"") mode = ""; continue }
        if (mode == "ansi") { if (c == "\\") i++; else if (c == "\047") mode = ""; continue }
        nx = substr(t, i + 1, 1)
        if (c == "\\") {
            if (nx == "\n") { i++; continue }
            inw = 1; qd = 1; i++; pc = "x"; continue
        }
        if (c == "\047") { inw = 1; qd = 1; mode = "sq"; pc = "x"; continue }
        if (c == "\"") { inw = 1; qd = 1; mode = "dq"; pc = "x"; continue }
        if (c == "$" && nx == "\047") { inw = 1; qd = 1; mode = "ansi"; i++; pc = "x"; continue }
        if (c == "#" && !inw) { while (i < n && substr(t, i + 1, 1) != "\n") i++; continue }
        if (c == " " || c == "\t" || c == "\r") { endword(); pc = c; continue }
        if (c == "(" && nx == "(") { endword(); arith = 2; i++; continue }
        if (c == "\n" || c == ";" || c == "|" || c == "(") { sepc(); pc = c; continue }
        if (c == ")") { endword(); cmdpos = 0; pc = c; continue }
        if (c == "<" || c == ">") { endword(); pc = c; continue }
        if (c == "&") {
            endword()
            if (nx == "&") { i++; cmdpos = 1; pc = "&"; continue }
            if (nx == ">") { i++; if (substr(t, i + 1, 1) == ">") i++; pc = ">"; continue }
            if (pc == ">" || pc == "<" || pc == "|") { pc = "&"; continue }
            lone = 1; cmdpos = 1; pc = "&"; continue
        }
        w = w c; inw = 1; pc = c
    }
    endword()
    # arithmetic that never closes: the scanner cannot tell, so the call is allowed
    if (lone && !waitseen && arith == 0) print "detached"
}
AWK

INPUT="$(cat 2>/dev/null || true)"
[ -n "$INPUT" ] || exit 0

BG="$(printf '%s' "$INPUT" \
    | jq -r 'if .tool_name == "Bash" and .tool_input.run_in_background == true then "yes" else "no" end' 2>/dev/null)" || BG=""
[ "$BG" = "yes" ] || exit 0

HIT="$(printf '%s' "$INPUT" \
    | jq -j '.tool_input.command // "" | strings' 2>/dev/null \
    | LC_ALL=C awk "$SCANNER" 2>/dev/null)" || HIT=""
[ "$HIT" = "detached" ] || exit 0

cat >&2 <<'MSG'
DETACHED BACKGROUND JOB BLOCK: this call sets run_in_background and also puts a job behind a lone `&`, so the tracked task ends at once and nothing watches the job (WC-10).
Make the long command itself the background task: remove the `&` (and any setsid or nohup wrapper), keep run_in_background true, and write its output to a file that you read with a bounded wait (a time limit and a check that the process still runs).
MSG
exit 2
