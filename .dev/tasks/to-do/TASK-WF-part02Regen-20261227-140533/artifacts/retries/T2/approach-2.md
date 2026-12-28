Implementer claims (A1 plus one fix pass):
- One DevState read (read_dev_state) in gather_facts; .dev files fed into the existing save lists (AC1, AC2, AC5).
- Unpushed commits named with update-ref and bundled from modules/.dev (AC1, AC2).
- Removal: submodule deinit -f, submodule init in main, delete modules/.dev, then unforced remove (AC3, AC4).
- Listing prints one .dev: line per worktree (AC5). Quotes in t2-result.md (AC8). Tests in the four files (AC6, AC7).
- Known miss: a staged .dev pointer in the parent index was not handled (F2.1).
