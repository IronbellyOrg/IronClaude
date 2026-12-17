pick: advice-3-a.md; runner-up: none; reason: only passing answer
## Task 23: Write the false-sentence worksheet

Acceptance criteria:
- T23.AC1: The file lists every candidate with a class; every FALSE-BY-SCORES entry has line, quote, v5.0.2 values and URL.
- T23.AC2: git diff of MODEL-TIERS.md against HEAD shows no FALSE-BY-SCORES sentence edited.

Steps:
1. Start from the start-of-task page. Optionally reapply the two attempt-2 edits to sentences this work package wrote (attempt-2.diff:252-258, 266-268), and do not touch any other sentence.
2. In the generating script, run the task's grep (`[0-9]|outscor|beat|higher|lower|cheaper|match|lose|ties|half`) over the final page's non-table lines, and add the Why cell of every section 4 row. Print a "Coverage" section with one line per hit: page line, class, and either the C-id of its entry or a short reason ("date only", "list number of a TRUE rule", "number also in a table cell"). The script must fail if any hit has no class.
3. For each FALSE-BY-SCORES entry, give the values as one line each in the form `Model field=value <- URL (v5-evidence.csv:N)`, read from the CSV row. Build "Source URLs" as the set of those rows' URLs. Delete any free-text sentence that says where values came from.
4. Rebuild C25 under that rule. Muse Wonder input 4.00 (csv:138), output 20.00 (csv:140) and cost per task 6.95 (csv:141) come from /models/muse-wonder. Cached input 0.20 comes from /articles/muse-wonder (csv:139). Muse Wonder Full input, cached input and output "subscription" come from /articles/muse-wonder (csv:131-133). HLE 39.0 and Terminal-Bench 52.0 come from /models/muse-wonder-high (csv:136-137). The Muse Wonder Full scores 50 / 48.5 / 57.1 come from /models/muse-wonder-full (csv:128-130).
5. Rebuild C23 the same way. Input 2.00 and output 6.00 come from /models/qwen3-8-max (csv:159, 161), and cached input 0.25 comes from /models/caching (csv:160).
6. Add a FALSE-BY-SCORES entry for section 5 rule 1. Quote the whole rule word for word from the final page, which in the attempt-2 page is the three lines starting "1. **Prune first.**", and record its line range. List the GPT-6.2 Astra / GPT-6 Astra and GPT-6.2 Sol / GPT-6.1 Sol values from csv:2,5-7,9,12-14,16,19-21,23,26-28 with their URLs, including the article and comparison URLs for the cached prices.
7. Classify rule 2 ("Drop dominated models") and rule 7 ("Gateway first … stays a Candidate") explicitly. GPT-6.2 Sol and GPT-6.2 Astra are served by the gateway but are still Candidates, the same fact C07 relies on, so record rule 7 with the right class and a note.
8. Recheck every existing entry under the per-row rule, C09, C12, C15, C16, C18 and C27 included, so that every value in a note matches its CSV row and no URL is missing.
9. Run the AC2 check over every FALSE-BY-SCORES and FALSE-BY-B quote, rule 1 included, against the page at HEAD and in the working tree. Run check_tables.py again.

differs-by: No source sentence or URL is written by hand. Every value an entry relies on appears as its own line, "model field=value <- URL (v5-evidence.csv:N)", copied from that evidence row. The entry's "Source URLs" line is exactly the set of those rows' URLs, so a value taken from an article page or the caching page always shows that page.
