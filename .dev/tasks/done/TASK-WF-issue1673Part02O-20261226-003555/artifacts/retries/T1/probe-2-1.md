0e9be9c8464e14224af8001b77531a42e1af130f
family: readback-shown-complete
defect form: a saved read is given back with state `complete` although one of its saved pages could not be parsed or lacks a needed field
command: grep -n -E -e 'break$|"complete"|state=end' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
242:                return _finish(folder, shape, "complete", "ok", pages, result)
248:            return _finish(folder, shape, "complete", "ok", pages, result)
270:    result.update(state=end["state"], reason=end["reason"], pages=end["pages"])
283:            break
coupled sites: none. Lines 242 and 248 (the live read) set `complete` only after the page parsed; line 270 copies the stored state and line 283 is the one place that keeps it after a page failed. The test file gets one new test for the damaged page.
after:
242:                return _finish(folder, shape, "complete", "ok", pages, result)
248:            return _finish(folder, shape, "complete", "ok", pages, result)
270:    result.update(state=end["state"], reason=end["reason"], pages=end["pages"])
285:            break
