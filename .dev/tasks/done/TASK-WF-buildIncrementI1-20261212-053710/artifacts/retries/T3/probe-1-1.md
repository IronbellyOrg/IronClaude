c34b3605e0be484630cf86305ff58db39fd5e2f7
## review r1-1 (A1): blocking family render-bare-number-window (F1.1)
defect form: a check that looks for a good reference anywhere near a number instead of at the number itself
command: grep -n -E '_OK\.search|\[max\(0|window' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py
before-output:
   54:            out.append(text[max(0, m.start() - 20): m.end() + 5])
coupled sites: problems() issue branch and pull request branch in render.py; test_render.py (new)
after:
54:            out.append(text[max(0, m.start() - 20): m.end() + 5])
