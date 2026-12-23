70f490123e5b2b40a2dc25647a9fa2939cefef38
family hook-writes-no-file
defect form: a here-string or heredoc in the hook, which bash may back with a temporary file
search command: grep -n -F -e '<<<' -e '<<' -- src/superclaude/hooks/scripts/launch-level-pre-push.sh
before-output: 523:    done <<<"$out"
coupled sites: the hook header sentence "No file is written"; the Constraints bullet "no file written"; every other input of the hook is read through a process substitution (lines 394, 525, 698, 785) or a redirect from an existing file
after: no hit of '<<<' or '<<' outside comments; the read loop of l2_remote_oids takes its input from < <(printf '%s\n' "$out")
