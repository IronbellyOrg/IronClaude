#!/usr/bin/env bash
# Branch-name census: tracked files naming a branch, excluding .dev, docs/testing, docs/releases, CHANGELOG.md.
cd "$(git rev-parse --show-toplevel)"
EX=(':!.dev' ':!docs/testing' ':!docs/releases' ':!CHANGELOG.md')
declare -A RE
for B in integration master staging main; do
  RE[$B]="origin/$B\b|refs/(heads|remotes/origin)/$B\b|\b$B (branch|ruleset)|\bbranch(es)? \`?$B\b|(--base|base:|base=|-b|checkout|rebase|against|into|onto) +[\`\"']?$B\b|branches: *\[[^]]*\b$B\b|\"$B\", *\"|, *\"$B\"\)|\b$B\`? *(←|→|->|<-)|(←|→|->|<-) *\`?$B\b|\`$B\` (and|or|to) \`|\`(integration|master|main|staging)\` *(,|and|or|to) *\`$B\`"
done
for B in integration master staging main; do git grep -lE "${RE[$B]}" -- . "${EX[@]}" | sed "s/\$/\t$B/"; done | sort | awk -F'\t' '{a[$1]=a[$1]?a[$1]","$2:$2} END{for(f in a)print f"\t"a[f]}' | sort
# code-literal forms in .py/.sh: BRANCH = "integration", ("master", ...), ["main"], case arms
for B in integration master staging main; do git grep -lE "[=,(\[] *[\"']$B[\"']|^ *$B *\\||\\| *$B *\\)" -- '*.py' '*.sh' ':!.dev' ':!tests' | sed "s/\$/\t$B/"; done | sort | awk -F'\t' '{a[$1]=a[$1]?a[$1]","$2:$2} END{for(f in a)print f"\t"a[f]}' | sort > /tmp/ident-code-literals.tsv
