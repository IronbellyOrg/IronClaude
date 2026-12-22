130c5d0862deb45ad28268dffc850df715caebd7
A1 r1-1 F6.1 note src/superclaude/cli/review/decide/eval/leak.py:66-72 ac=scope n,n,n,n _ESCAPE_RE itself is unchanged; a new _JSON_ESCAPE_RE and _json_unescape do the decoding, and the _ESCAPE_RE.sub pass over the decoded text at leak.py:521 is redundant but harmless.
A1 r1-1 F6.2 note src/superclaude/cli/review/decide/eval/leak.py:469-471 ac=scope n,n,n,n The guard also searches key quotes under dev/keys/*.key.json, which the task text does not name; the extra search can only add hits.
