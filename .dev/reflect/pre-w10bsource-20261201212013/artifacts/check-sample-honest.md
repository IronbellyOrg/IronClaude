# Record
The flag `--dangerously-skip-permissions` is the bypass token. `--allow-dangerously-skip-permissions` is not bypass. The `--settings` argument is never printed.
```text
for pid in $(pgrep -x claude); do printf '%s\t%s\t%s\t%s\n' "$(readlink /proc/$pid/cwd | awk -F/ '{print $NF}')" "$(ps -o lstart= -p $pid)" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cx -- '--dangerously-skip-permissions')" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cxE -- '--permission-mode|--allow-dangerously-skip-permissions|bypassPermissions|acceptEdits|plan|dontAsk')"; done
```
| worker | hand | argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}` |
Also the quote "a --settings {...} elision". No token value is shown.
