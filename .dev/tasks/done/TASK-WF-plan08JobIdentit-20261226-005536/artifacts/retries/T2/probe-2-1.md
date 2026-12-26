ccba5a81e2fc932fa40c9007f8ddf827f978a0a9
family: inherited-env
defect form: a shell variable added by this task holds the hook input, and under an inherited allexport setting it is passed on in the environment of the program the script starts, which fails for input over about 128 KiB
command: grep -n -E 'launch_hook_last=|launch_hook_pieces=|launch_hook_read$|set \+a' src/superclaude/hooks/scripts/launch-job-identity.sh
before:
65:        launch_hook_pieces=()
66:        launch_hook_last=''
70:                    launch_hook_last=$piece
77:                launch_hook_last=$piece
86:    launch_hook_read
coupled sites: lines 70 and 77 assign the one plain variable that holds input (launch_hook_last); line 65 is an array, and bash never passes an array on; line 86 is the one call, so one line before it covers every assignment; the local variable piece ends with the function, before any program is started
after:
65:        launch_hook_pieces=()
66:        launch_hook_last=''
70:                    launch_hook_last=$piece
77:                launch_hook_last=$piece
88:    set +a
89:    launch_hook_read
