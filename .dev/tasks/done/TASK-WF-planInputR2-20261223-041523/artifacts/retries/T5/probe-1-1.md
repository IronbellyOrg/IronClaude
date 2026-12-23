b1dc4b187311d9aaad95ebdcabb329640354b05e
family script-failure-as-refusal: a script failure is read as a refused reply.
search: grep -n -E 'run_script|code != 0|code == 0' .dev/issues/1104/research/run.py
before: 185:            if code == 0:
before: 340:    elif code != 0 or not result or result.get("is_error"):
before: 494:    if done.returncode != 0:
before: 970:def run_script(ctx: Ctx, name: str, *args: str) -> tuple[int, str]:
before: 1001:    return run_script(ctx, "build_shortlist.py", "--out", str(work))
before: 1023:        if code == 0:
before: 1034:    return run_script(
before: 1058:        if code != 0:
before: 1082:    code, _ = run_script(
before: 1087:    if code != 0:
coupled: screen_stage, judge_stage, merge_stage.
after: 981:        raise Unfinished("infra", f"{name} failed") from None
after: 982:    if done.returncode not in (0, 1):
after: 983:        raise Unfinished("infra", f"{name} failed")
