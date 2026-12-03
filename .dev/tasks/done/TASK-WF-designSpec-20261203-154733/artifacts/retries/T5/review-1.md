b0b94f296a40dd9820c6758ee3f4993719c551b8 a52096d3bf24d9f7e17fa612da3bf5783a62503a

AC marks (review r1-1): T5.AC1 and T5.AC7 unmet
F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=tests/observe/test_sweep_join.py:183 anchor="covers an empty id, an unknown id, no sweep row, outside scope, matched and a duplicate row id" chk=amiss:y,false:n,harm:n,constraint:n family=t5-ac1-case-coverage fix=add the missing cases first=start origin=new: join cases not pinned
F1.2 sev=blocking trigger=B1 ac=T5.AC7 at=tests/observe/test_sweep_join.py:417 anchor="shows the pane identical to stage 1 with `show_sweep` off" chk=amiss:y,false:n,harm:n,constraint:n family=t5-ac7-rendered-pane fix=compare rendered desk, pinned heights first=start origin=new: rendered pane not compared
