model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed: met at review-2.md:3. | Keep the layout. Numbers now go through `show`, and the expected texts stay the same. |
| T4.AC2 | Not missed: met at review-2.md:4. | Keep. Leave the verdict order in `pass_rule` as Task 2 wrote it; the edit at attempt-2.md:56 is not needed. |
| T4.AC3 | Not missed: met at review-2.md:5. | Keep. The kept line prints through the same `run_row`. |
| T4.AC4 | Not missed: met at review-2.md:6. The test for an absent `rulings` was added in attempt 2 (attempt-2.md:302). | Keep both assertions. `added.chars` and the ruling counts print through `show`, with no upper bound. |
| T4.AC5 | Not missed: met at review-2.md:7. | Keep. Case names and reasons print through `cell`. |
| T4.AC6 | Not missed: met at review-2.md:8. | Keep. |
| T4.AC7 | Not missed: met at review-2.md:9. | Keep the expected values. Quartiles and sums are computed on `Fraction` values, not floats. |
| T4.AC8 | Not missed: met at review-2.md:10. | Keep. |
| T4.AC9 | Met at review-2.md:11, but its test plants only wrong types (attempt-2.md:345), never a too-large number. The blocker sits here: attempt-2.md:146 lets any whole number through to the bare `str()` at attempt-2.md:91 (review-2.md:16). | Print the five fields with `cell(x.get(key))`, which prints a whole number of any size in full. Add the hostile-value test of step 7. |
| T4.AC10 | Met at review-2.md:12, but the test checks only some of the seven spread rows (attempt-2.md:362, attempt-2.md:364). | Assert all seven spread rows, both with no both-accepted pair and with exactly one. |
| T4.AC11 | Not missed: met at review-2.md:13. | Keep. |
| T4.AC12 | Not missed: met at review-2.md:14. | Keep. |
| T4.AC13 | Not missed: met at review-2.md:15; last full run at extras-2.md:8. | Capture the failing-first run and the passing run again for the new code. |

differs-by: The report prints every value through two formatters that work for any size, and computes on exact fractions, with no upper bound on input. Earlier attempts narrowed the input (attempt-2.md:26, attempt-2.md:35, attempt-2.md:40) or guarded one formatter (attempt-2.md:79-82), so each review found the next unguarded spot.

steps:
1. Do not re-create `TOO_LARGE`, and leave `whole()` as Task 1 wrote it. Do not use the reviewer's suggested fix (print `not recorded` for a large whole number). The task text says a whole number in a superseded line is "printed as it is", and a token kind is added whenever it is a whole number that is not negative.
2. Make one input change, in `number()`: `return type(value) in (int, float) and value >= 0 and value != math.inf`. Then `pairs` itself refuses infinity; not-a-number already fails `>= 0`. Do not call `math.isfinite`, because it raises on a huge whole number.
3. Add `from decimal import Decimal` and `quantiles`, then these formatters. `str()` refuses a whole number of more than 4300 digits, while `str(Decimal(n))` should print it in full. I have not run this; the test in step 7 proves it.
   ```python
   def show(value: object) -> str:
       """A number of any size, rounded to four decimals for reading; str() alone refuses over 4300 digits."""
       units = round(Fraction(value) * 10_000)
       full, rest = divmod(abs(units), 10_000)
       return "-" * (units < 0) + str(Decimal(full)) + (f".{rest:04}".rstrip("0") if rest else "")


   def part(cut: Fraction) -> str:
       """A cut as a fraction and a percentage."""
       below = f"/{show(cut.denominator)}" if cut.denominator > 1 else ""
       return f"{show(cut.numerator)}{below} ({show(cut * 100)}%)"


   def cell(value: object) -> str:
       """A text on one line that a table and a UTF-8 file can hold, a whole number in full, else `not recorded`."""
       if type(value) is int:
           return show(value)
       if not isinstance(value, str):
           return NOT_RECORDED
       return " ".join(value.splitlines()).replace("|", "/").encode("utf-8", "replace").decode()
   ```
4. In `pass_rule`, change only two number texts, because they also call `str()` on values of any size. The cut text becomes `median cut {part(held['cut'])} over {n} pairs, at least {part(CUT_MIN)}`. The token text becomes `median tokens B {show(held['tokens']['B'])}, A {show(held['tokens']['A'])}`. Change nothing else there.
5. Rebuild `report` and its helpers with the sections, order and wording of attempt-2.md:66-210, with these replacements:
   - Drop `clean` and `seen`. Every text from a line, the case file or `plan["differences"]` goes through `cell`, including the case name in `run_row`, in the pair table, in `name()` and in the list of pairs not run. An empty reason still prints `-` in run rows and in the late list.
   - A superseded line prints `f"{key} {cell(x.get(key))}"` for its five fields.
   - Every number read from a line, or computed from one, goes through `show`. That covers added total, code and tests, `added.chars`, the four token kinds, seconds, ruling counts, token totals, tokens per accepted result, ratios and summed seconds. The two `no_product_change` numbers do too. Leave no bare `str()` or f-string on such a value.
6. Make the arithmetic exact. Turn every value in `measures` into a `Fraction` before `five` calls `quantiles`, because `quantiles` on plain whole numbers divides into floats and can overflow. Sum seconds as `sum((Fraction(x.get("seconds", 0)) for x in live if x["side"] == s), Fraction(0))`. The Wilson range may stay in floats, because it reads only pair counts.
7. Write the tests first. Reuse those at attempt-2.md:221-391, but replace the one at attempt-2.md:246-266, which asserts the dropped bound. Extend the thin-case test to all seven spread rows. Add one test that builds these inputs inside its body (pytest may try to print a huge number used directly as a parameter), with `BIG = 10 ** 5000`:
   - a superseded line with `BIG` in each of `case`, `side`, `repeat`, `state` and `reason`: the text holds `"case 1" + "0" * 5000`;
   - a superseded line with `-BIG` as `repeat`, and one with `None`, `1.5`, `True`, `[]` and `{}` in the five fields: each of those five prints `not recorded`;
   - a superseded line of side A with `BIG` input tokens: the superseded figure for A shows it in full;
   - two both-accepted pairs with `BIG` in seconds, in added total, code, tests and chars, in all token kinds and in the ruling counts;
   - two both-accepted pairs with seconds of `1.7e308` on each line;
   - a run whose reason is `"a\r\nb\u2028c|d\ud800"`: its row stays on one line.

   For each input assert that the last line equals `rule(lines)["verdict"]` and that `text.encode("utf-8")` works. Also assert that infinity and not-a-number as `seconds` raise `ValueError`, that seconds of `123456.5` print as `123456.5`, and that a pair with A 10 and B 15 shows the cut `-1/2 (-50%)`.
8. Capture the failing run to `./artifacts/t4-red.md` before writing `report`, using the evidence command in the plan's Constraints.
9. Before the final run, read `report`, `run_row`, `five` and `pass_rule` once from top to bottom. Confirm that every value taken from `lines`, `cases` or `plan` reaches the text only through `show`, `part` or `cell`. The exceptions are values already known to be small: `side`, `repeat` and `state` of checked lines, pair counts, and the allowance.
10. Run `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` captured to `./artifacts/t4-green.md`, then `uv run ruff check .dev/eval-workspaces/exp-subtract-first/`. All tests of Tasks 1 to 3 must pass unchanged.
