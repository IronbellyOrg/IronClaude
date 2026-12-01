#!/usr/bin/env bash
# Old and new forms of the ten assignment sites, compared on edge inputs.
set -u -o pipefail
fail=0
chk() { # chk <label> <old> <new>
    if [ "$2" != "$3" ]; then
        printf 'DIFF %s: old=[%s] new=[%s]\n' "$1" "$2" "$3"
        fail=1
    else
        printf 'same %s\n' "$1"
    fi
}
TAB=$'\t'
inputs=("" "ISSUE a b" $'ISSUE a\nISSUE b' $'\nISSUE x' $'XISSUE a\nENTRY q' "ISSUE")
item=ISSUE
for i in "${!inputs[@]}"; do
    input=${inputs[$i]}
    o=$(printf '%s\n' "$input" | grep -E "^$item " | head -n 1)
    n=$(grep -E "^$item " <<<"$input" | sed -n 1p)
    chk "130/$i" "$o" "$n"
done
lines=("" "ESCALATED why=a why=b" "x why=" "why=z" $'why=1\nwhy=2')
for i in "${!lines[@]}"; do
    line=${lines[$i]}
    o=$(printf '%s\n' "$line" | tr ' ' '\n' | sed -n 's/^why=//p' | head -n 1)
    n=$(tr ' ' '\n' <<<"$line" | sed -n 's/^why=//p' | sed -n 1p)
    chk "139/$i" "$o" "$n"
done
caches=("" "bob${TAB}yes" "bob${TAB}yes"$'\n'"al${TAB}no" $'\n'"al${TAB}no" "${TAB}maybe")
for login in bob al zed ""; do
    for i in "${!caches[@]}"; do
        PERM_CACHE=${caches[$i]}
        o=$(printf '%s' "$PERM_CACHE" | awk -F'\t' -v l="$login" '$1 == l {print $2; exit}')
        n=$(awk -F'\t' -v l="$login" '$1 == l {print $2; exit}' <<<"$PERM_CACHE")
        chk "304/$login/$i" "$o" "$n"
    done
done
outs=("" "ERR a" $'ok\nERR b\nERR c' $'\nERR d' "no err")
for i in "${!outs[@]}"; do
    out=${outs[$i]}
    o=$(printf '%s\n' "$out" | grep '^ERR ' | head -n 1)
    n=$(grep '^ERR ' <<<"$out" | sed -n 1p)
    chk "559/$i" "$o" "$n"
done
tables=("" "H${TAB}34${TAB}MERGED${TAB}no" "H${TAB}34${TAB}MERGED${TAB}no"$'\n'"H${TAB}35${TAB}OPEN${TAB}yes" $'F\t34\ta.py')
for num in 34 35 99; do
    for i in "${!tables[@]}"; do
        table=${tables[$i]}
        o=$(printf '%s\n' "$table" | awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $3; exit}')
        n=$(awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $3; exit}' <<<"$table")
        chk "572/$num/$i" "$o" "$n"
        o=$(printf '%s\n' "$table" | awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $4; exit}')
        n=$(awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $4; exit}' <<<"$table")
        chk "583/$num/$i" "$o" "$n"
        # line 595: the same awk program as line 572, with the number held in n
        n=$num
        o=$(printf '%s\n' "$table" | awk -F'\t' -v n="$n" '$1 == "H" && $2 == n {print $3; exit}')
        r=$(awk -F'\t' -v n="$n" '$1 == "H" && $2 == n {print $3; exit}' <<<"$table")
        chk "595/$num/$i" "$o" "$r"
    done
done
names=("" "Foo" $'Foo\r' $'Foo\r\nBar' $'\nX' "null" $'a\r\r\nb' $'Fo\ro')
for i in "${!names[@]}"; do
    raw=${names[$i]}
    o=$(printf '%s' "$raw" | head -n 1 | tr -d '\r')
    name=$raw
    name=${name%%$'\n'*}
    name=${name//$'\r'/}
    chk "616/$i" "$o" "$name"
done
titles=("" "T" $'T1\nT2' $'\nT2' $'T1\n')
for i in "${!titles[@]}"; do
    PRJ=$(jq -n --arg t "${titles[$i]}" '{title: $t}')
    o=$(jq -r '.title // ""' <<<"$PRJ" | head -n 1)
    n=$(jq -r '.title // ""' <<<"$PRJ")
    n=${n%%$'\n'*}
    chk "783/$i" "$o" "$n"
done
words=("" "moved x" $'moved\nother' $'\nfoo' "  spaced y")
for i in "${!words[@]}"; do
    out=${words[$i]}
    o=$(printf '%s\n' "$out" | head -n 1 | awk '{print $1}')
    n=$(sed -n 1p <<<"$out" | awk '{print $1}')
    chk "1044/$i" "$o" "$n"
done
[ "$fail" -eq 0 ] && echo "ALL SAME" || echo "SOME DIFFER"
