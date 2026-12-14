<!-- stub: copy the block below, replace every placeholder (the text in angle brackets) with its value, and print the one filled block last; every key stays, none is added -->

```yaml
release:
  status: complete | partial | stopped | checked
  stop: <one of ORIGIN, RECORD, NOT_ANCESTOR, PREP, REVIEW, CHECKS, PR_SELECT, MERGE_SHAPE, or null>
  version: <X.Y.Z>
  record:
    parent: <parent issue number or null>
    commit: <first 8 characters of the record commit or null>
  staging_tip: <first 8 characters or null>
  release_pr:
    number: <number or null>
    head: <first 8 characters or null>
  last_good_pin: <first 8 characters of the release branch tip before the merge, or null>
  merge_commit:
    sha: <first 8 characters or null>
    first_parent: <first 8 characters or null>
    second_parent: <first 8 characters or null>
  shape: <pass | stop why=<token> | not_run>
  tag:
    name: <vX.Y.Z or null>
    kind: <annotated | null>
    peel: <first 8 characters of the commit the remote tag peels to, or null>
  release_url: <GitHub release URL or null>
  merge_back:
    pr: <number or null>
    state: <open | merged | not_opened | null>
  coder: "Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and does not touch or judge the Coder bump PR."
  next: /sc:post-release vX.Y.Z
```
