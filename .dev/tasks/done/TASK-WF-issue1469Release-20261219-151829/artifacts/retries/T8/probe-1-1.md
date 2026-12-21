7952599f19dc1e04308337be5f315d3bd44072bb
family stale-go-pipeline: command: grep -n -i -e 'one go' -e 'the go' docs/developer-guide/release-pipeline.md
  before: line 81 and line 124 ; after: line 124 stays (Stage 2 is release testing, which keeps its own go)
