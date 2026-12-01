451e05e744e8341e27534b376d459bcaf5885791
family: domain-count-wording
defect form: a case description or expected file states a domain or item count the input files do not have
command: grep -n -i -E "four|three path domains|path domains" .dev/eval-workspaces/sc-reflect/evals/evals.json
1306:          "text": "REPORT lists the four REQ- rows"
1432:      "description": "Valid, cited criteria in a plan that touches three path domains (src, docs, deploy): S_domains >= 3 fires rule 4, so the run is still Tier 2 and no issue-derived rule lowers it. citation_rate 1.0.",
after:
1306:          "text": "REPORT lists the four REQ- rows"
1432:      "description": "Valid, cited criteria in a plan that touches three path domains (src, docs, deploy): S_domains >= 3 fires rule 4,
