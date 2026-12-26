54989309a2e23854deb6fa78ef11c057240bd751
family: docstring-inputs
defect form: a description in score.py says a result comes from a list of inputs "alone" and the list leaves out an input the function takes (the pass rule).
command: grep -n -F -e 'alone' -- .dev/eval-workspaces/exp-finding-followups/score.py
before:
3:Counts the five pass lines and decides the verdict from answer rows, rating rows and the cases file alone.
117:    """Why stage 2 is not run, from stage 1 alone, or empty text."""
coupled sites: score.py:117 is about the stage and is true (stop reads the lines of stage 1 only); no other sentence of score.py lists inputs.
after:
4:rule alone. No model is started here.
117:    """Why stage 2 is not run, from stage 1 alone, or empty text."""
(line 3 now reads "Counts the five pass lines and decides the verdict from answer rows, rating rows, the cases file and the pass"; the sentence ends on line 4)
