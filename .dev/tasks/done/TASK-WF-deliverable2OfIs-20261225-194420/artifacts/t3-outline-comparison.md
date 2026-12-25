# Lines read with and without an outline (Task 3, FR-2.3)

No model was used and no reviewer pass was run on this file. The three ways are the frozen ways of Part E of `t1-frozen-cases.md`, and the judgement follows Part F.

## 1. The frozen file is unchanged

- Stored in `t1-frozen-cases.sha256`: `b50d0b26febaa90c84e2c032f3109f707918f533b5587ff09fbbb462dc64bc46`, taken at 2026-12-25T19:58:20Z.
- Re-computed with `sha256sum` at 2026-12-25T20:05:32Z, before the first step below: `b50d0b26febaa90c84e2c032f3109f707918f533b5587ff09fbbb462dc64bc46`. The two values are equal.

## 2. The case and the state of the index

- File: `src/superclaude/pr_submit/fsm.py` of this checkout, 1440 lines (`wc -l`). It was not edited.
- Frozen line: L = 244. Frozen function: `evaluate_push_decision`, lines 221 to 252.
- Index of this checkout, read with `codegraph_status` at 2026-12-25T20:05:32Z: `fresh` ("Changes since index: 0 added, 0 modified, 0 removed"). Codegraph version 1.6.2. The candidate is therefore measurable.
- No way used the function name to pick. Each pick used only the number 244 and the start lines the way had in front of it.

## 3. The three ways

### 3.1 The outline way

- Query: `codegraph_node` with `file: "src/superclaude/pr_submit/fsm.py"`, `symbolsOnly: true` and this checkout as `projectPath`.
- Answer: 75 lines. They are one header line, one empty line, the line `**Symbols**`, 70 symbol lines, one empty line and one hint line. The 70 symbols are 21 variables, 3 classes, 1 method and 45 functions, each with its start line only. The header line is long, because it also lists files that use this one.
- Pick: the function or method with the last start line at or above 244 is the one that starts at line 221. The next function, method or class in the outline starts at line 255.
- Read: lines 221 to 254, which is 34 lines.
- Lines in front of the reader: 75 + 34 = 109.
- Range picked: 221 to 254. It holds the whole of `evaluate_push_decision` (221 to 252): yes.

### 3.2 Today's way

- Search: one Grep of the file for `^\s*(async\s+def|def|class)\s` with line numbers.
- Answer: 49 lines (3 classes, 1 method, 45 functions).
- Pick: the last such line at or above 244 is line 221 (`def evaluate_push_decision(`, no indentation). The next such line with the same or smaller indentation is line 255.
- Read: lines 221 to 254, which is 34 lines.
- Lines in front of the reader: 49 + 34 = 83.
- Range picked: 221 to 254. It holds the whole of `evaluate_push_decision`: yes.

### 3.3 The whole-file way

- Read of the whole file: 1440 lines. The number is the file's line count from `wc -l`; the file was not read in full again for this task, because a whole-file read puts every line in front of the reader by definition.
- Lines in front of the reader: 1440.
- Range: 1 to 1440. It holds the whole of `evaluate_push_decision`: yes.

## 4. The numbers

| Way | Lines of query or search output | Lines read | Lines in front of the reader | Range picked | Holds lines 221 to 252 |
|---|---|---|---|---|---|
| Outline | 75 | 34 | 109 | 221 to 254 | yes |
| Today's (Grep, then the surrounding function) | 49 | 34 | 83 | 221 to 254 | yes |
| Whole file | 0 | 1440 | 1440 | 1 to 1440 | yes |

Saving of the outline way:

- Against today's way: (83 - 109) / 83 = -31.3 percent. The outline way puts 26 more lines in front of the reader than today's way, so it saves nothing; it costs 31.3 percent more.
- Against the whole-file read: (1440 - 109) / 1440 = 92.4 percent fewer lines.
- For comparison, today's way against the whole-file read: (1440 - 83) / 1440 = 94.2 percent fewer lines.

The 20 percent rule of FR-2.5 ("at least 20% fewer lines read") is applied to today's way and not to the whole-file read, because today's way is what deliverable 1 prescribes (`refs/auggie-prompts.md` line 10, "read the surrounding function"). Against today's way the saving is -31.3 percent, which is below 20 percent.

## 5. The Part F judgement

- "No check and no finding lost": the range of the outline way (221 to 254) and the range of today's way (221 to 254) each hold the whole of `evaluate_push_decision` (221 to 252). By the frozen rule nothing is lost.
- No reviewer pass was run on this file. The judgement rests only on whether the two ranges hold the whole function, as frozen.
- Both ways picked the same range, so the outline changes nothing about what is read here. It only makes the list that is read first longer, because the outline also lists the 21 module-level variables and adds 5 lines around the list (75 - 49 = 26 = 21 + 5).

## 6. What this does and does not show

- One file and one line were measured. On this file the outline is the longer of the two lists.
- The outline gives two things the Grep does not: the full signature of each function and the kind of each symbol. This comparison counts lines only, as frozen, and gives those no weight.
- The result does not show that an outline is never shorter. A file with few module-level names and many nested helper functions could give another result; that case was not frozen and was not measured.
