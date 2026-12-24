b4ee47a1b659844602736e6a9277070fa945a141
family pack-pick-text (F1.1)
defect form: a summary line states something the row does not say
search command: grep -n -F -e "no pick" src/superclaude/cli/review/decide/pipeline/quick.py
before-output: 505 
family reply-prefilter (F1.2)
defect form: a reply is filtered or renamed before the contract's row rules see it
search command: grep -n -E -e "_reply_matches|reply_rows" src/superclaude/cli/review/decide/pipeline/quick.py
before-output: 389 394 416 419 541 560 562 578 579 640 648 662 
family by-stage-count (F1.3)
defect form: a count in the result is filed under a stage the call record does not give it
search command: grep -n -F -e "by_stage" src/superclaude/cli/review/decide/pipeline/quick.py
before-output: 669 
family panel-flags (F1.4)
defect form: a block of the result leaves out a part the contract lists for it
search command: grep -n -E -e "extra\[.panel.\]|resolve_panel" src/superclaude/cli/review/decide/pipeline/quick.py
before-output: 155 484 488 
coupled sites: the pack and the result are both built in _write_result; _close_call and finish share the reply rows; the reconciliation test asserts the stages
after: grep -n -F -e "no pick" -> 529 
after: grep -n -E -e "_reply_matches|reply_rows" -> 407 565 583 589 591 609 610 679 688 703 
after: grep -n -F -e "by_stage" -> 713 
after: grep -n -E -e "extra\[.panel.\]|resolve_panel" -> 157 500 505 511 
