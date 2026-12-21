<!-- Fill every key from the stage results and confirmed reads. Use null for unknowns and none for no remaining work. Print the block, never save it as state. -->

```yaml
release_pipeline:
  status: <complete | partial | stopped>
  stage: <prep | testing | release | pin>
  version: <X.Y.Z>
  version_reason: <why prep chose this version>
  prep_pr: <url>
  parent: <candidate issue>
  promotion_pr: <url>
  fix_prs: <list>
  verdict: <testing verdict>
  issues_filed: <list>
  release_pr: <url>
  tag: <tag name>
  release_url: <url>
  merge_back_pr: <url>
  coder_pin_pr: <url>
  human_work: <what a person still needs to do>
  next: <one sentence or none>
```
