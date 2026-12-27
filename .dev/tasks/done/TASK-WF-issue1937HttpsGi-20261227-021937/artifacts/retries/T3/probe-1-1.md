d56ec46f6191ae07b1eeb76860470252e42415c1
family: pin-shown-failing
defect form: a test the plan calls a pin uses the new argument `medium_unreadable` of `mark` (or the new option) for its setup, so it fails against the unchanged code.
search: grep -n "medium_unreadable=\|--medium-unreadable\|--reviews-only" tests/skills/test_workflow_remediation.py
before:
2885:    out = _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "3"))
2890:    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "1"))
2912:            "medium-ids", "--package", str(leaf), "--reviews-only", "--review", final
2916:    _printed(_mark_cli(leaf, "--review-digest", "--medium-unreadable", str(total)))
2928:    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "2"))
2946:    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", str(n)))
2956:    rm.mark(pkg, medium_unreadable=1)
2965:    out = _printed(_mark_cli(pkg, "--medium-unreadable", "2"))
2977:            "--medium-unreadable",
3001:        p = _mark_cli(pkg, "--review-digest", f"--medium-unreadable={bad}")
3004:    rm.mark(pkg, medium_unreadable=2)
3005:    rm.mark(pkg, medium_unreadable=0)  # 0 removes no item
3012:    _printed(_mark_cli(pkg, "--medium-unreadable", "2", "--review-digest"))
3025:    rm.mark(pkg, medium_unreadable=2)
coupled sites: only line 3025 sits in a pin test (`test_mark_without_the_option_leaves_medium_unreadable_alone`, line 3021). Every other hit is inside a test the plan calls red first (lines 2884 to 3019), where failing against the unchanged code is required. The second pin (`test_place_writes_a_new_contract_without_medium_unreadable`, line 3031) seeds its contract as text and has no hit.
after:
2886:    out = _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "3"))
2890:    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "1"))
2911:        _run("medium-ids", "--package", str(leaf), "--reviews-only", "--review", final)
2917:    _printed(_mark_cli(leaf, "--review-digest", "--medium-unreadable", str(total)))
2928:    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "2"))
2946:    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", str(n)))
2956:    rm.mark(pkg, medium_unreadable=1)
2965:    out = _printed(_mark_cli(pkg, "--medium-unreadable", "2"))
2977:            "--medium-unreadable",
2997:    _printed(_mark_cli(pkg, "--medium-unreadable", "0"))
3001:        p = _mark_cli(pkg, "--review-digest", f"--medium-unreadable={bad}")
3004:    rm.mark(pkg, medium_unreadable=2)
3005:    rm.mark(pkg, medium_unreadable=0)  # 0 removes no item
3012:    _printed(_mark_cli(pkg, "--medium-unreadable", "2", "--review-digest"))
after note: no hit is left inside a pin test; the pin at line 3021 now seeds its contract as text, and both pins pass against the start snapshot (./artifacts/t3-pins-on-start.md:8).
