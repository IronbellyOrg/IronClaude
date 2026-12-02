41f7bdbb8ae27cfc365f8957cb411c4143da6806
tree=96a4ac7159f9dec1906f6722fe5213c3a572d291
AC marks: T3.AC1 met src/superclaude/cli/review/telemetry.py:449; T3.AC2 met src/superclaude/cli/review/telemetry.py:450; T3.AC3 met src/superclaude/cli/review/telemetry.py:527; T3.AC4 met src/superclaude/cli/review/telemetry.py:572
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/telemetry.py:448-465 anchor="appended after all existing columns so the old column order is unchanged" chk=n,n,n,y family=column-order fix=add the optional-group columns in _reviewer_columns after the severity setdefault loop first=A1 origin=new: _flatten_reviewer adds the optional columns inside the row, so output_by_severity_* columns land after them in a fresh table
