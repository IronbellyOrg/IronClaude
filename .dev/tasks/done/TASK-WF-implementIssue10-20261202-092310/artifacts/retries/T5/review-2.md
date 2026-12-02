start=35f9db540f9e60ab84e27e28df2719183caae63f tree=24c55f9ff2d0ab7001302dda57e3d7cc2afa0b74
F2.1 resolved
T5.AC1 met .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:35 (eight sections in order, required strings present)
T5.AC2 unmet .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:54 findings F2.2
T5.AC3 not yet checkable at review time (no commit existed; nothing under rp-10-gq1-results/)
F2.2 sev=blocking trigger=B1 ac=T5.AC2 at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:54 anchor="Every number in section 5 is derived in the file from a figure that the file cites by path (the BRIEF.md standard deviation, the chosen run count)" chk=y,n,n,y family=run-count-derivation fix=State the formula n = 2((z_alpha + z_beta) x s / d)^2 with the target effect d, show how 27 follows from it with the cited s, or say plainly that 27 is a design choice and the minimum detectable effect is the derived number; use the BRIEF.md standard deviation in a stated conversion or explain why it is replaced first=A1 origin=late: section 5 gives no runs-per-arm formula, drops the BRIEF.md standard deviation and takes 27 as an input
F2.3 sev=blocking trigger=B4 ac=scope at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:40 anchor="model pins taken from the tier file" chk=n,n,n,y family=model-pins fix=In section 4 name the tier file, say that reviewer and judge model ids are read from it and recorded before the first run, and that a model the tier file does not pin makes the run INVALID first=A1 origin=late: section 4 never mentions the tier file
F2.4 sev=minor trigger=none ac=scope at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:105 anchor="SKILL.md lines 87, 311, 313, 328, 453 to 455 and 952 to 954" chk=n,n,n,n family=flip-list fix=Add the line 313 decision-order sentence to the list, or say why it is unchanged, and add current line numbers first=A1 origin=late: section 7 does not name line 313
F2.2 resolved
F2.3 resolved
