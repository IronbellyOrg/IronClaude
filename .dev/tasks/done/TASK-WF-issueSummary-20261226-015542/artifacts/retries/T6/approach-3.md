Implementer claims (attempt 3, not evidence):
- After the revert the section 'The question for the owner' was appended again, word for word as in attempt 2 (brief step 1).
- The file of every cited line number is now data: artifacts/t6-line-files.tsv, 387 rows for 627 numbers. Six reader helpers (Sonnet) each read one part of the document, decided the file from the sentence and opened it at the cited line; all rows came back 'ok'. The parent did not read all 280 sentences itself.
- One helper labelled two rows of document line 1499 a second time as line 1500; the parent removed that duplicate pair. Nothing else in the rows was changed.
- Compared once with attempt 2's rule: exactly the 15 numbers of review 2 differ, and the parent read each of the 15 beside the source line. A second probe found 166 quotations of the document near their recorded line; the other 109 quoted strings before a single number are section headings, which stand above the cited line.
- t6-checks.py holds no rule that works out a file; check 3 compares the table with the document and each number with the length of its recorded file, prints every table row, and tests itself on two altered copies (both reported).
- Believed met: T6.AC1 to T6.AC4.
