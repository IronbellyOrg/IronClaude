b4ee47a1b659844602736e6a9277070fa945a141
family symlink-claim (F3.1)
defect form: a read in the run folder that does not refuse a link, against the note that says it does
search command: grep -n -F -e "read_bytes" src/superclaude/cli/review/decide/pipeline/quick.py
before-output: 431 436
coupled sites: the module docstring lines 13-14; line 436 reads the reply file and is already guarded
after: grep -n -F -e "read_bytes" src/superclaude/cli/review/decide/pipeline/quick.py -> 434 437 
