099f3ce64a05509ad65f68a096a553d4e5cdaecc
family=help-excerpt-wrap
defect form: a quoted line of help output differs from what the command prints
command: grep -n 'Has no effect: this route' docs/testing/release/guides/D12-reflect.md
before:
60:  --promote / --no-promote        Has no effect: this route never promotes
coupled sites: the other help excerpt lines in the same block of that file (lines 60 to 66), compared with the piped output of `superclaude reflect run --help`
after:
60:  --promote / --no-promote        Has no effect: this route never promotes the
