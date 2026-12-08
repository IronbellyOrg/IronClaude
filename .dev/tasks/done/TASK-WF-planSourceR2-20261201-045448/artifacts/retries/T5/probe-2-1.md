3fdd6ac88fa401420e930c2989d59ce14f26373e
## Family anchor-score-mismatch, widened (from review r2-1, finding F3.1)
defect form: a worked line whose reason matches the anchor of a different score than the one given. The first probe searched only Consequence wording; this one lists all 35 worked lines and each was compared with its anchor.
command: grep -n -E '^\| (Bug\|Feature\|Task\|Decision\|Question) \| [0-3] \|' -- docs/reference/complexity-framework.md
before:
52:| Bug | 1 | Fix 0.5 hours plus test 1 hour: 1.5 hours |
53:| Feature | 2 | Command 3, formatter 2, docs 1, tests 2: 8 hours |
54:| Task | 1 | Move and fix references: 2 hours |
55:| Decision | 1 | 2 hours to gather how much disk the artifacts use and what the audit needs |
56:| Question | 1 | 2 hours to set up and run one trial |
71:| Bug | 1 | One script in `scripts`; the test is in `tests` and does not count |
72:| Feature | 2 | `cli/report` and `docs` (two areas); the formatter in `cli` makes three |
73:| Task | 1 | All five scripts and their references are in `scripts` |
74:| Decision | 2 | `cli/review` (the tool) and `docs` (the audit text) |
75:| Question | 1 | The hook lives in `hooks` |
90:| Bug | 0 | The cause is known and reproduced |
91:| Feature | 1 | Which layout users need is unverified; everything else is known |
92:| Task | 0 | Nothing is unknown |
93:| Decision | 1 | How large the artifacts get is measured; what the audit needs is not |
94:| Question | 3 | Nobody has tried it, so the answer itself is the unknown |
109:| Bug | 0 | A revert undoes it; nobody else is affected |
110:| Feature | 1 | Nothing is released yet, so a wrong layout pick costs the doer a rework and nobody else |
111:| Task | 1 | A missed reference breaks a caller until someone finds it |
112:| Decision | 2 | A wrong pick reaches the people who audit the reviews: a too-short time loses artifacts, which can 
113:| Question | 1 | A wrong "yes" means a message goes out without the warning and a reviewer asks for a rewrite |
128:| Bug | 0 | Stands alone |
129:| Feature | 2 | An open pull request edits the same formatter file |
130:| Task | 0 | Stands alone |
131:| Decision | 1 | One open issue about the audit trail |
132:| Question | 0 | Stands alone |
147:| Bug | 0 | The doer decides |
148:| Feature | 2 | The owner has to choose the layout |
149:| Task | 0 | The doer decides |
150:| Decision | 2 | The owner picks the retention time |
151:| Question | 0 | The doer runs the trial and reports |
166:| Bug | 0 | Quote the variable |
167:| Feature | 2 | Flat and nested layouts are close |
168:| Task | 0 | One way to move files |
169:| Decision | 2 | 30 and 90 days are close; forever is the third |
170:| Question | 1 | Read the hook code or run a trial; the trial is clearly better |
176:| Bug | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
177:| Feature | 2 | 2 | 1 | 1 | 2 | 2 | 2 | 12 |
178:| Task | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 |
179:| Decision | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 11 |
180:| Question | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 7 |
audit result: 34 of 35 lines match their anchor; line 93 (Decision, Unknowns 1) does not: one of two points is unverified; line 91 (Feature, Unknowns 1) names only the layout as unverified without a share, so its reason is made explicit (one of five points).
coupled sites: the five-cases table row for Decision, and the tier check sentence.
after:
91:| Feature | 1 | One of five open points, which layout users need, is unverified; the other four are known |
93:| Decision | 2 | One of two points is unverified: disk use of the artifacts is measured, what the audit needs is not |
re-audit: the Decision Unknowns line now names one of two points unverified (anchor 2); the sum row reads 12.
