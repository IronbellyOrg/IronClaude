eb40df35c3448ac4d14bcfebfd50319598755709
family: undo-caveat
defect form: a text that gives the undo step without "unless another settings file sets it to true"
search: grep -n -E "set it to .false|Set it to .false|false in \{|unless another" CHANGELOG.md docs/getting-started/installation.md src/superclaude/cli/install_user_setup.py
before: CHANGELOG.md:9 lacks the condition; installation.md:689 and install_user_setup.py:306 carry it (installation.md:420 is another setting)
coupled sites: none
after: CHANGELOG.md:9 now carries the condition
