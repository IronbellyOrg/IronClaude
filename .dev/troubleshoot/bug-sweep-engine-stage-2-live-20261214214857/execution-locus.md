# Execution locus

PRINT-SITE: /home/coder/.aidev/logs/engine-tick.log (cron stdout of `engine tick --module sweep`) and the sweep JSON reports under /home/coder/workspaces/IronClaude/.dev/sweeps/
RUN-SITE: src/superclaude/cli/sweep/module.py:335 (coverage_incomplete), src/superclaude/cli/sweep/contract.py:83 (fingerprint), src/superclaude/cli/coord_watch/observation.py:241 (run_mismatch) @ host cron process, /home/coder/.aidev/engine-venv/bin/superclaude (frozen build of integration f35f298da), no Orca identity
SAME-ENV: no
OBSERVE-VIA: artifact-file
