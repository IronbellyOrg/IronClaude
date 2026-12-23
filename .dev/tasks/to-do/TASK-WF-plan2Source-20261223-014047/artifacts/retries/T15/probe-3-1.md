826ca04595f496dff2bb2feff631ef1e543db365
family forged-owner (F3.1)
defect form: a line claims a state of its own while it belongs to another entry
search command: grep -n -E -e "_LIST.match|_HEADING.match|_DELIMITER.match" src/superclaude/cli/review/decide/pipeline/legend.py
before-output: 141 163 166 
coupled sites: record_entries only; tests/skills/test_decide_protocol.py
after: under_a_state added; indented entries under a stated entry get an empty state
