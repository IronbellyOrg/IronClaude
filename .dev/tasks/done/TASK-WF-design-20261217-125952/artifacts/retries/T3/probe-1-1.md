d6077307bb7b30248a0c9d6d4712c79f6bdf97ac
family=anchor-dropped-compares-presence-not-value
defect form: finish decides manifest-anchor-dropped from whether the new anchor is empty, not from whether it equals the stored one
search: grep -n -F -e manifest-anchor-dropped -e 'beside and' -e 'anchor_commit' src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
before:
18:                       line also carries `anchor_commit=` and `anchor_check=` when that manifest
27:                       hex, is refused (manifest-anchor-dropped, manifest-anchor-invalid)
567:    stored = (_read_manifest(path) or {}).get("anchor_commit")
572:            "anchor_commit": stored,
736:    carried = (existing or {}).get("anchor_commit") if mode == "beside" else None
740:        anchor_kind="commit" if anchor else "tag", anchor_commit=stored, since=since
746:    report = report.replace("`<anchor_commit>`", f"`{stored or 'none (tag route)'}`")
797:    anchor = data.get("anchor_commit")
803:    if beside and not anchor:
806:        if old and _is_complete(old) and old.get("anchor_commit"):
807:            emit("finish", "REFUSED", reason="manifest-anchor-dropped")
coupled sites: the module docstring entry of finish (dropped refusal), the carry code in cmd_stub, the finish tests in tests/skills/test_post_release_anchor.py
after:
18:                       line also carries `anchor_commit=` and `anchor_check=` when that manifest
27:                       pair whose anchor is not 40 hex, is refused (manifest-anchor-dropped,
568:    stored = (_read_manifest(path) or {}).get("anchor_commit")
573:            "anchor_commit": stored,
737:    carried = (existing or {}).get("anchor_commit") if mode == "beside" else None
741:        anchor_kind="commit" if anchor else "tag", anchor_commit=stored, since=since
747:    report = report.replace("`<anchor_commit>`", f"`{stored or 'none (tag route)'}`")
798:    anchor = data.get("anchor_commit")
804:    if beside and data.get("anchor_kind") != "commit":
808:        stored = old.get("anchor_commit") if old and _is_complete(old) else None
810:            emit("finish", "REFUSED", reason="manifest-anchor-dropped")
