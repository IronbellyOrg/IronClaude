7ca55d6a3669449a0455f0a387f3202c46fc4b3b
family: line-check-coverage
defect form: a line number cited in the delivery file that the line check of t6-checks.py never compares with the length of a file, while the log reports the check as complete
command: grep -n -E '\bLines? [0-9]' docs/designs/decide-call-sites.md
before:
11 hit lines: 45, 800, 860, 873, 1140, 1240, 1250, 1280, 1330, 1370, 1550 (the word 'Line' or 'Lines' with a capital; the check matched lower case only, so the 16 numbers on these lines were not looked at). Each is a SITE.
two more numbers were skipped without a word because the check found no file for them: delivery file line 46 ("Step 1 of the same file (line 28)", the file is named on line 45) and line 878 (a 'Command: none' line above the entry's 'File and step' line). Each is a SITE. A grep cannot find these; the script now lists any such number itself.
coupled sites: t6-checks.py line 95 (the pattern), lines 107 to 108 (the silent skip), the result line of the check, the saved log t6-checks.log; "line N of `<file>`" on delivery file lines 1250 and 1550 and "Line N of that file" on 1240, where the file is named after the number
note: this entry was written after the script was changed and rerun, not before as the rule asks; the before-output is the grep run made before the change, on the delivery file, which the fix does not touch
after:
the same 11 hit lines (the delivery file is unchanged). The check now matches the word in any letter case, reads "line N of `<file>`" as the file named after the number, carries "the same file" over from the line before, gives every field line of an entry the entry's own file, and lists and fails any number without a file. The rerun reports: 627 line numbers are cited in the file, 627 of them checked, out of range: 0, without a file: 0.
