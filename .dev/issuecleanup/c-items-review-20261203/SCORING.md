# Scoring framework for the coordinator C-items review (2026-12-03)

Every reviewer uses this file and nothing else to score. Score from evidence on `origin/integration` (run `git fetch origin` first) and the issue text; write UNVERIFIED next to any score that rests on something you could not check.

## The three scores (whole numbers 1 to 5)

### Value: what the owner gains when it ships
| Score | Meaning |
|---|---|
| 5 | Prevents a harm that already happened and recurs (a wrong action, a lost or stalled worker, a wrong close or merge), and nothing else prevents it today |
| 4 | Prevents a likely, costly harm, or removes owner work that happens most days |
| 3 | A real but occasional gain, or a safety net for a rare case |
| 2 | Tidiness, consistency or documentation with a small practical effect |
| 1 | No clear user-visible gain; speculative or for a future that may not come |

Cite the evidence: an issue comment, an incident, a log, or "none found".

### Complexity: what it costs to build and prove
| Score | Meaning |
|---|---|
| 1 | Under 2 hours: text or one small code change plus one test |
| 2 | 2 to 6 hours: one module or one contract section, tests, no live run |
| 3 | 6 to 16 hours: several files or two subsystems, or a short live check |
| 4 | 16 to 40 hours: new mechanism, many tests, a live run with real sessions |
| 5 | Over 40 hours, or depends on Orca or Coder changes outside this repo, or on unbuilt items |

### Uniqueness: how much is NOT already covered
| Score | Meaning |
|---|---|
| 5 | Nothing existing or planned does any of it |
| 4 | Small overlap: an existing piece does a sliver |
| 3 | About half is already done or planned elsewhere |
| 2 | Mostly covered by existing code, a merged pull request or another open issue |
| 1 | Fully covered already: the issue can close as delivered or duplicate |

Name the overlapping code (path) or issue number.

## Derived numbers
- **Priority** = Value x Uniqueness / Complexity, rounded to one decimal. High means worth doing soon.
- **Ponytail verdict** (one word, from the ponytail-audit lens "does it need to exist, what is the smallest version"): `drop` (not needed), `merge` (fold into another issue, name it), `shrink` (keep only the core; say which part), `keep` (needed as written), `done` (already delivered).

## Output per issue (one file each: `<N>.md` in this folder)
```
issue: <N>
title: <short>
value: <1-5> | <one-line reason with evidence>
complexity: <1-5> | <one-line reason, hours>
uniqueness: <1-5> | <one-line reason, overlapping path or issue>
priority: <value x uniqueness / complexity>
verdict: <drop|merge|shrink|keep|done> | <one line: what to do>
smallest_version: <one or two sentences: the least that solves the real problem>
current_or_planned: <what exists today (paths, PRs) and what other issues plan>
depends_on: <issue numbers or none>
unverified: <what you could not check>
```
Plain English, no em or en dashes, repo-relative paths.
