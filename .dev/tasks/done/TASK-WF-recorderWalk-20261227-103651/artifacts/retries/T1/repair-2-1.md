813adeb6040609a2f340d73becd1f7f36ea11f27
reviewed=52b50e647dc075feddc5869a1fd958455b1b0b9b ref=r2-1
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py:116 anchor="a candidate file cannot be read (it may be a writer)" chk=n,n,n,y family=unreadable-candidate-crash fix=Put the last-hour check and the _fault call under an OSError handler that returns unreadable, with a test for each helper case. first=A1 origin=new: An unreadable helper still stops the walk.
applied tree=8f5b9ab104f608b9b1cbfee5c5f64cf6e009fd4a
