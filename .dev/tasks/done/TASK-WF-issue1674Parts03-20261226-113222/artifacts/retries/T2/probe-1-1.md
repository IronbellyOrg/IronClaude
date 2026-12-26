19e570931607ed59b3b010db8a756a50e907b89b
family: unresolved-path-commit
defect form: a commit that shown_commits returns is not printed in the packet
command: grep -n -e shown_commits -- .dev/eval-workspaces/exp-finding-followups/answer.py
before:
103:def shown_commits(repo, pool, finding):
125:            for commit, subject in shown_commits(repo, pool, finding):
coupled sites: line 125 is the only caller; it sits inside "if path:", so a finding with an unresolved path prints no commit. No other site.
after:
108:def shown_commits(repo, pool, finding):
132:        for commit, subject in shown_commits(repo, pool, finding):
after note: the one caller (line 132) now sits outside "if path:"; the hit stays because it is the call itself.

family: diff-header-parse
defect form: the line-number state of the diff reader is not reset at the start of a second file section, so header lines read as changed lines
command: grep -n -e 'new = ' -- .dev/eval-workspaces/exp-finding-followups/answer.py
before:
91:    found, new = [], None
94:            new = int(re.match(r"@@ -\S+ \+(\d+)", line)[1])
coupled sites: the git diff call above the loop (its options decide what the loop has to read); finding F1.5 of the same review asks for fixed options there.
after:
94:    found, new = [], None
97:            new = None
99:            new = int(re.match(r"@@ -\S+ \+(\d+)", line)[1])
after note: line 97 is the new reset at a "diff --git " line.

family: non-utf8-silent
defect form: a text that is not UTF-8 makes a reader return nothing, and the packet says nothing about it
command: grep -n -e UnicodeDecodeError -- .dev/eval-workspaces/exp-finding-followups/answer.py
before:
30:    except UnicodeDecodeError:
89:    except UnicodeDecodeError:
coupled sites: line 30 (_file, text of Task 1, complete) returns None for a file that is not UTF-8 and the packet then says "(not present at the pool commit)"; that is recorded as a minor in the notes of Task 1 (F1.2, F2.2) and is not edited here. Line 89 (changed_lines) is the site to fix; its caller build_packet prints the note.
after:
30:    except UnicodeDecodeError:
92:    except UnicodeDecodeError:
after note: line 92 now returns None and build_packet prints "(the changed lines of this commit are not UTF-8 text)"; line 30 is unchanged by design (see coupled sites).
