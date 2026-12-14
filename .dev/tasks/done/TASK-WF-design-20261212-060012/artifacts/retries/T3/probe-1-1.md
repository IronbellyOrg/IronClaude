f31cd538f6bfac9d88d1f8f80c91bd972819eeff
family unreachable-leg
  defect form: a leg whose failing input is also caught first by an earlier leg
  command: grep -n -F -e "tags[-1]" -- scripts/release_prep.py
  before: 367:    elif version is None and current and tags and _vt(current.group(1)) > tags[-1]:|421:        newest = ".".join(map(str, tags[-1])) if tags else "none"|422:        if tags and _vt(version) < tags[-1]:|473:    newest = tags[-1] if tags else (0, 0, 0)|547:    newest = "v" + ".".join(map(str, tags[-1]))|
  coupled sites: _leg_version_format and _leg_tag_absent
family sha-leak
  defect form: a CHECK line or refusal text that prints the merge commit sha or a ref built from it
  command: grep -n -F -e "ctx['ref']" -e 'ctx["ref"]' -- scripts/release_prep.py
  before: 514:        return False, f"[Unreleased] could not be read at {ctx['ref']}"|524:    return not lost, f"{len(lost)} entry line(s) of {ctx['ref']} lost" + (|627:        ctx["ref"] = f"{ctx['commit']}^1"|628:    ctx["base_text"] = _show(ctx["ref"], "CHANGELOG.md")|
  coupled sites: _leg_entries_kept detail strings
  after (unreachable-leg): 367:    elif version is None and current and tags and _vt(current.group(1)) > tags[-1]:|421:        newest = ".".join(map(str, tags[-1])) if tags else "none"|422:        if tags and _vt(version) < tags[-1]:|551:    newest = "v" + ".".join(map(str, tags[-1]))|
  after (sha-leak): 623:    ctx["label"] = ctx["ref"]|632:        ctx["ref"] = f"{ctx['commit']}^1"|636:    ctx["base_text"] = _show(ctx["ref"], "CHANGELOG.md")|
