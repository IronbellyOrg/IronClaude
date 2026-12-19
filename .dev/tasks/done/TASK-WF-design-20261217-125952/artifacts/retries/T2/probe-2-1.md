fcb85372c88717cda16389afc1fbb5350bf912a3
family=anchor-docstring-autofollow-tags
defect form: a docstring says a fetch writes only a tracking ref, but git also auto-follows origin tags that point into the fetched history
search: grep -n -F -e 'only the one remote-tracking ref' -e 'remote-tracking' -e 'auto-follow' src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
before:
25:Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
27:`anchor` writes only the one remote-tracking ref of the default branch, like `lineage`.
coupled sites: the Writes paragraph of the module docstring (lineage line and anchor line); the comment lines of cmd_lineage and cmd_anchor next to their fetch
after:
25:Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
28:does: that branch's remote-tracking ref and any origin tag git follows automatically with it.
