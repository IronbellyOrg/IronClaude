2abb138520aa1b1c383e355ee7bf5e11b1634e3e
family status-wording
defect form: a sentence of the status document that names the wrong section for the quoted figures, or a figure not copied from a named evidence file.
command: grep -nE 'section 2|about [0-9]+ MB|measured with|MB' .dev/estimation/evidence/estimator-status.md
before-output:
3:...and the one section that quotes figures (section 2) is checked by...
63:- The raw pages under ... are about 70 MB (measured with du on this host) ...
coupled sites: tests/estimate/test_estimator_status.py (the growth paragraph test), README bullet.
after:
3:Written on 1 December 2026. This document says what phase 1 of the claim estimator delivers, where each piece lives, what is blocked and what unblocks it, whi
(no match for a size figure; line 3 now names the growth section)
