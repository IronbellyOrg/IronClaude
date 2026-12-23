6d66246279f1cbbbdfb63e7a3a56279c7accdf1e
family jev-usage-missing: a missing usage is checked too late.
search: grep -n 'usage' .dev/issues/1104/research/run.py
before: 330:    usage = (result or {}).get("usage") or {}
before: 332:        name: usage[key]
before: 334:        if type(usage.get(key)) is int
before: 345:        call.status, call.reason = "unavailable", "a usage count is missing"
before: 457:    usage, answers = shape.get("usage") or {}, shape.get("answers") or {}
before: 458:    if not (shape and isinstance(usage, dict) and isinstance(answers, dict)) or any(
before: 464:        name: usage[f"{name}_tokens"]
before: 466:        if type(usage.get(f"{name}_tokens")) is int
before: 481:        call.status, call.reason = "unavailable", "a usage count is missing"
before: 580:            "usage_fields": sorted(fields_seen),
before: 581:            "jev": {"status": jev.status, "usage_fields": sorted(jev.tokens)},
family jev-spend-uncounted: a request bypasses the running total.
search: grep -n 'call_jev\|reserve_spend' .dev/issues/1104/research/run.py
before: 430:def call_jev(conf: dict, state, questions: dict) -> Call:
before: 540:    jev = call_jev(
before: 1303:def reserve_spend(ctx: Ctx, conf: dict, requests: list) -> bool:
before: 1339:        if not reserve_spend(ctx, run.conf, requests):
before: 1343:            calls = list(pool.map(lambda r: call_jev(run.conf, *r), requests))
after: 345:        call.status, call.reason = "unavailable", "a usage count is missing"
after: 464:        call.status, call.reason = "unavailable", "a usage count is missing"
after: 547:    elif reserve_spend(ctx, conf, [(state, question)]):
