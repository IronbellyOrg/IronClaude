4853be811d31b337a2fac96499dbf402f54c5946

## family: unchecked-path-in-command

defect form: a path a session wrote into a contract is put into the next command line, where white space or a leading dash turns part of it into another option.
command: grep -n -E -e 'plan_path|report_path|saved\b' -- .dev/eval-workspaces/exp-autonomy-suite/run.py
before:
.dev/eval-workspaces/exp-autonomy-suite/run.py:109:    report = _inside(box, fields.get("report_path"))
.dev/eval-workspaces/exp-autonomy-suite/run.py:161:    plan_path = plan["report_path"]
.dev/eval-workspaces/exp-autonomy-suite/run.py:162:    plan_file = _inside(box, plan_path)
.dev/eval-workspaces/exp-autonomy-suite/run.py:168:    review_command = f"/sc:spec-panel-stoprule @{plan_path} --mode critique --unattended"
.dev/eval-workspaces/exp-autonomy-suite/run.py:180:        saved = f".dev/job/2-review-1/spec/{Path(plan_path).name}"  # the copy review 1 made before it started
.dev/eval-workspaces/exp-autonomy-suite/run.py:181:        if _inside(box, saved) is None:
.dev/eval-workspaces/exp-autonomy-suite/run.py:182:            return stop("plan-review", "no saved copy")
.dev/eval-workspaces/exp-autonomy-suite/run.py:184:        again = f"--re-review {review['report_path']} --baseline {saved} --report-dir .dev/job/2-review-2"
.dev/eval-workspaces/exp-autonomy-suite/run.py:191:    build = f"/sc:implement --unattended --report-dir .dev/job/3-build --plan-review {review['report_path']} {plan_path}"
coupled sites: the three command lines at run.py:168, 184 and 191 take `report_path` of the plan step and of a review. Every such value has passed `read_contract` (line 109), which hands it to `_inside`; so one check in `_inside` (run.py:74-82) covers all three. `saved` (line 180) is built from the file name of the plan path under a fixed folder, so it holds no white space once the plan path holds none, and it cannot start with a dash. The revised copy (also through `_inside`) is only copied, never put into a command.
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:112:    report = _inside(box, fields.get("report_path"))
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:164:    plan_path = plan["report_path"]
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:165:    plan_file = _inside(box, plan_path)
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:171:    review_command = f"/sc:spec-panel-stoprule @{plan_path} --mode critique --unattended"
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:183:        saved = f".dev/job/2-review-1/spec/{Path(plan_path).name}"  # the copy review 1 made before it started
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:184:        if _inside(box, saved) is None:
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:185:            return stop("plan-review", "no saved copy")
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:187:        again = f"--re-review {review['report_path']} --baseline {saved} --report-dir .dev/job/2-review-2"
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:194:    build = f"/sc:implement --unattended --report-dir .dev/job/3-build --plan-review {review['report_path']} {plan_path}"

## family: contract-check-crash

defect form: reading a contract raises an error class that the check does not catch, so the step is not recorded as failed (wider than the entry in probe-1-1.md, which looked only at paths).
command: grep -n -E -e 'except |yaml\.load|construct_' -- .dev/eval-workspaces/exp-autonomy-suite/run.py
before:
.dev/eval-workspaces/exp-autonomy-suite/run.py:67:    def construct_mapping(self, node, deep=False):
.dev/eval-workspaces/exp-autonomy-suite/run.py:68:        keys = [self.construct_object(key, deep=True) for key, _ in node.value]
.dev/eval-workspaces/exp-autonomy-suite/run.py:71:        return super().construct_mapping(node, deep=deep)
.dev/eval-workspaces/exp-autonomy-suite/run.py:81:    except (OSError, ValueError):  # a name the file system refuses (too long, a zero byte) names no file
.dev/eval-workspaces/exp-autonomy-suite/run.py:88:        fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
.dev/eval-workspaces/exp-autonomy-suite/run.py:89:    except (yaml.YAMLError, ValueError, OSError):
coupled sites: run.py:88-89 only (`_mapping`, the one place a contract is read; both callers, the step contract and the plan package's contract, go through it). Lines 67-71 run inside that `yaml.load` call, so what they raise is caught at line 89.
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:67:    def construct_mapping(self, node, deep=False):
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:68:        keys = [self.construct_object(key, deep=True) for key, _ in node.value]
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:71:        return super().construct_mapping(node, deep=deep)
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:84:    except (OSError, ValueError):  # a name the file system refuses (too long, a zero byte) names no file
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:91:        fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:92:    except (yaml.YAMLError, ValueError, OSError, RecursionError):  # RecursionError: nesting too deep to read
