# Decision card A: how to name the nightly report files

**The choice.** Decide how the nightly report job should name the files it writes, so that anyone can find last month's report without asking.

**Why now.** The job writes about 30 files a month with random names such as `report-x7f3.csv`. Support staff asked for findable names twice in the last quarter (support ticket log, entries 112 and 140).

**Terms used.** A "sequence number" means a running count that goes up by one each night (report-0001, report-0002).

**Option 1: date in the name** (`report-2026-11-30.csv`).
- Benefit: a person can find a report by date alone (support ticket log, entry 140).
- Cost: two runs on the same day need a suffix, about one hour of work to add.
- Reversibility: easy; renaming 30 files a month takes a script of a few lines.

**Option 2: sequence number in the name** (`report-0031.csv`).
- Benefit: names never collide, even with two runs in one day.
- Cost: nobody can tell the date from the name, so staff need a lookup table.
- Reversibility: easy for the same reason as option 1.

**Option 3: do nothing** (keep the random names).
- Benefit: no work now.
- Cost: the two support requests stay open and keep coming back.
- Reversibility: fully reversible, nothing changes.

**Recommendation: option 1.** Basis: it answers the support requests in entries 112 and 140 directly, and its only cost is a one-hour suffix rule. Most teams in our industry name files this way.

**What each answer does.** Yes to option 1: the job is changed this week and old files are renamed by script. Option 2: the job is changed and a lookup table is added. Option 3: no change, the support requests stay open.

**The one decision asked of you:** approve option 1, choose option 2, or choose option 3.
