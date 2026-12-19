2d6fe99ac860abd302f9db2d801a046bd10dd556
review-1 (A1) of T12
F12.1 sev=blocking trigger=B1 ac=T12.AC1 first=start origin=new: write_calls() is not asserted exactly for each new case
F12.2 sev=blocking trigger=B4 ac=scope first=start origin=new: the repeat-run exception can write a watcher piece again after the approval
F12.3 sev=blocking trigger=B4 ac=scope first=start origin=new: an assignee-add is verified on the read-back alone when GitHub's answer has no assignee list, and not only after a timeout
