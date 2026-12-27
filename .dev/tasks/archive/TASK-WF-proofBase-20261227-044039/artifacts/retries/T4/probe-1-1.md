a4953a948db31cd28b5d04982f83eb11e5483f94
family verify-names-file: verify stops without naming the changed file
search: grep -n 'raise ValueError' common.py
52:        raise ValueError(f"no file in the check folder {check}")
61:        raise ValueError(f"missing file: {', '.join(missing)}")
69:        raise ValueError(f"already frozen: {target.name}")
85:        raise ValueError(f"no freeze file {target.name}")
93:        raise ValueError(f"changed since the freeze: {', '.join(changed)}")
112:        raise ValueError(f"refused commit or path: {commit!r} {path!r}")
117:        raise ValueError(f"no file {path} at {commit}")
134:        raise ValueError(f"row fields differ: {sorted(set(row) ^ ROW_KEYS)}")
136:        raise ValueError(f"unknown role or state: {row['role']}, {row['state']}")
138:        raise ValueError(f"a flag needs {sorted(FLAG_KEYS)}")
144:                raise ValueError(f"case {row['case']} already has an ok row")
157:                raise ValueError(f"{path}: missing value {name}")
165:        raise ValueError("draw needs case ids and the rule values scored and pilot")
after: recorded files are compared by name before the rule file is read; two tests added
