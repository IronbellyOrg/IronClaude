ddcc45831bf19edfd636bb43415167d1eb70ef88
A1 r1-1 F1.1 minor docs/designs/issue-watcher.md:794 ac=T7.AC2 amiss=n,false=n,harm=n,constraint=n doc precision: "min(N − 50, 50)" reads negative for N of 50 or less; the test uses count - capped, never below 0; optionally write max(0, min(N − 50, 50))
