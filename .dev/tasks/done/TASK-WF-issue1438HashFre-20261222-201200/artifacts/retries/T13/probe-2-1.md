b490ea02a660361953d8a03d7f28da7daf158d3a

## family: qwen-seat

- Defect form: a sentence says no template can seat qwen4-max, while an excluded first model lets a later model be picked.
- Search: grep -n -E 'seat it|first model|lists qwen4-max|qwen4-max in a template|seat qwen4-max' tests/review/grader_eval/comparison.md
- Before: comparison.md:8, :111, :129
- Coupled sites: comparison.md:129 (follow-up wording); comparison.md:8 (option in the plain-words block).
after:
8:- Add a way to seat qwen4-max: a second change to the tier file or template format, then a Qwen template.
111:- The scoring code marks qwen4-max as shippable, but a shipped template must return its setup from a plain `panel resolve` (nothing excluded), and no one-seat template does that for qwen4-max: a f
