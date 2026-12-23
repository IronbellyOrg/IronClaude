ebbf1164f136365d40930e6fcc672f9cbcf77612
family=found-count-10k
defect: the found count is blanked by set alone (`s10k`), also for an arm that judged there
search: grep -n 's10k' .dev/issues/1104/research/run.py .dev/issues/1104/research/score.py
before: run.py:264,757,810,1286,1407,1418; score.py:16,17,73,260
coupled: score.py:73 (screen_only), score.py:84 (found); run.py:1286 (wordrank keeps retention only on s10k) and run.py:1407,1418 (jev screens only on s10k) name the two arms that judge nothing there
after: score.py:73 reads `set_name == "s10k" and arm in AT_10K`
