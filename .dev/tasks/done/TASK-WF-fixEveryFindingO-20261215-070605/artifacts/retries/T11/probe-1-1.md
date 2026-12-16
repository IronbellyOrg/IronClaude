c6d64aed4ab29638fabfd343106c3f24a818c807
family length-assertion: no assertion or sentence about length in the command file or its test
command: grep -nE "length|lines\|files\|words" tests/commands/test_release_command.py
before:
test_command_file_states_no_length_of_any_kind with a regex over line, file, word and character counts
after:
0
