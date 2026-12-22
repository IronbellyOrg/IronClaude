f408c80b84366c622a8b18b88206c78da18e0c87
A1 r1-1 F1.1 note tests/review/test_review_cluster.py:372-376 ac=T5.AC1 amiss=n,false=n,harm=n,constraint=n shape() flattens the clusters and compares only (id, fp), so a change in cluster grouping between the inherited-lens and own-lens blocks would not show; the spec asks only that the two clusterings match.
