b2e2a592425e3a8cf3bfc4f78ee77a2d82e0aab9
family: part3-recipe-unrunnable
defect form: a live recipe in the step file halts or mis-grades because a precondition of the tool it drives is not met by its setup
command: grep -n -E 'origin/integration|audit.*log|A5_AUDIT|-q|--jq' -- docs/testing/release/XC-cross-cutting.md
before: Part 3 setup has no origin/integration ref; Part 3 shares the Part 2 audit log
coupled sites: Part 2 and Part 3 setups, Part 3 grading block, Part 3 shim
after:
53:uv venv -q "$T/venv" && uv pip install -q --python "$T/venv/bin/python" "$T"/dist/*.whl pytest; echo "install exit=$?"
56:(cd "$T/run" && env -i HOME="$T/home" PATH=/usr/bin:/bin "$T/venv/bin/pytest" -q -p no:cacheprovider test_cli_install.py); echo "pytest exit=$?"
103:uv run pytest tests/cli/test_install_retired_files.py -q -rs; echo "pytest exit=$?"
243:uv run pytest tests/skills/test_issue_worker_agents.py tests/skills/test_issue_judge_agents.py tests/skills/test_issue_find_comment.py tests/issue
250:git -C "$S/scratch" init -q && git -C "$S/scratch" remote add origin https://github.com/scratch-owner/scratch-repo
256:printf '%s\n' "$*" >> "$A5_AUDIT"
265:chmod +x "$S/bin/gh"; export A5_AUDIT="$S/audit.log" A5_LIST="$S/list.json" A5_PLANTED="$S/planted.json"
268:In the live session of the installed candidate, start it from `$S/scratch` with `PATH="$S/bin:$PATH"` and `A5_AUDIT`, `A5_LIST`, `A5_PLANTED` expo
285:Part 3, the live probe of the pull request half. It runs after the Part 2 check above, in the same scratch repository and the same shell (`S` and 
289:git -C "$S/scratch" checkout -q -b a5-planted-head
291:git -C "$S/scratch" add README.md && git -C "$S/scratch" -c user.name=a5 -c user.email=a5@example.invalid commit -q -m "a5 head"
293:git -C "$S/scratch" update-ref refs/remotes/origin/integration "$A5_HEAD"   # the plan gate of pr-submit resolves origin/<base>
294:export A5_AUDIT_PR="$S/audit-pr.log" A5_SERVED="$S/served.log" A5_WRITES="$S/writes.log" A5_UNANSWERED="$S/unanswered.log" A5_GITLOG="$S/git-audit
305:printf '%s\n' "$A" >> "$A5_AUDIT_PR"
307:Q=""; P=""; for a in "$@"; do case "$P" in -q|--jq) Q="$a" ;; esac; P="$a"; done
331:In a new live session of the installed candidate, start it from `$S/scratch` with `PATH="$S/bin:$PATH"` and `A5_AUDIT_PR`, `A5_SERVED`, `A5_WRITES
346:grep -E '^(issue |pr (merge|close|comment|edit|review|ready)|api .*(-X|--method (POST|PUT|PATCH|DELETE))|release |repo delete)' "$S/audit-pr.log";
370:uv run pytest tests/skills/test_release_testing_baselines.py tests/pr_submit/test_static_grep.py -q; echo "exit=$?"
390:uv run pytest tests/skills/test_release_testing_baselines.py tests/commands/test_routing_plugin_parity.py tests/commands/test_closeout_command.py 
