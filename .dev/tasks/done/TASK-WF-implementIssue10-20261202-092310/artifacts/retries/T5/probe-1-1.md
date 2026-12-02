35f9db540f9e60ab84e27e28df2719183caae63f
family: sd-source
defect form: the section 5 derivation names no BRIEF.md figure
command: grep -n -e "BRIEF" -- .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
before: (no output)
coupled sites: section 5 "Derived numbers" paragraph only; the AC wording "(the BRIEF.md standard deviation, the chosen run count)"
after: filled in after the fix

family: cited-path
defect form: a path the rule cites that does not exist as written
command: grep -n -e "bin/" -- .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
before: 40:- **One run.** ... (built by the rig's own `bin/build-sandbox.sh`, never in this checkout) ...
coupled sites: the same sentence in section 4 only; no other bin/ path is cited
after: filled in after the fix
after: (sd-source) 54:**Derived numbers.** The one measured spread of per-run found fract
after: (cited-path) 40:- **One run.** One fresh headless Claude Code process in a throwawa
