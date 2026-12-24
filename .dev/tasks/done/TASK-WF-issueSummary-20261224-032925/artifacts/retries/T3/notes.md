cbc7d190ca6bf0a5f1f32c90701c3e51ce5f3832
A1 r1-1 F1.4 minor .dev/issues/1731/research/jevrun.py:287 ac=scope n,n,n,n send --step full --first N records the sample step's decision; the plan never runs that
A1 r1-1 F1.5 minor tests/skills/test_issue_jev_forms_run.py:184 ac=T3.AC1 n,n,n,n the seconds assertion would pass on 0, and a later wave is tested against the 40 million limit only
A1 r1-1 F1.6 note .dev/issues/1731/research/jevrun.py:298 ac=scope n,n,n,n the runner also refuses a send when a new issue's text looks secret-like, which the task did not ask for
A2 r2-1 F2.1 minor .dev/issues/1731/research/jevrun.py:291 ac=scope n,n,n,n same as F1.4
A2 r2-1 F2.2 minor .dev/issues/1731/research/jevrun.py:302 ac=scope n,n,n,n a dry run does not show that a secret-like new issue would make the real send refuse; 0 of the 31 real ones are flagged
A2 r2-1 F2.3 minor .dev/issues/1731/research/jevrun.py:327 ac=scope n,n,n,n score after a full-list send counts its tokens on top of the projections, so the printed advance list can shrink
