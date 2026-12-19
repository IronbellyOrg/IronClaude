35c130c1479fd3cb00d8ead97611d59f79e41182
family=forms-table-cell-length
defect: a cell of the forms table has more than one sentence or states driver behaviour
command: grep -nE -e "wave 13|one ruling|--take-over" src/superclaude/commands/iteration-clickup.md
before:
21:Explicit only: a person types `/sc:iteration-clickup`, a coordinator session starts it on the person's reco
27:/sc:iteration-clickup --resume <run id> [--config <path>] [--refresh] [--take-over]
35:| `--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff
36:| `--resume <run id> [--config <path>] [--refresh] [--take-over]` | Continues a run at its first unfinished
50:The first line is the call the planning skill's wave 13 makes.
90:- Any flag not in the table (including `--unattended`, `--import-receipt`, `--default-repo`, `--due`, `--li
97:| `/sc:iteration-plan` | Makes the plan this command reads, and calls it at wave 13; this command plans not
coupled sites: the three cells of the forms table, lines 35-37
after:
21:Explicit only: a person types `/sc:iteration-clickup`, a coordinator session starts it on the person's reco
27:/sc:iteration-clickup --resume <run id> [--config <path>] [--refresh] [--take-over]
36:| `--resume <run id> [--config <path>] [--refresh] [--take-over]` | Continues a run at its first unfinished
50:The first line is the call the planning skill's wave 13 makes.
90:- Any flag not in the table (including `--unattended`, `--import-receipt`, `--default-repo`, `--due`, `--li
97:| `/sc:iteration-plan` | Makes the plan this command reads, and calls it at wave 13; this command plans not
