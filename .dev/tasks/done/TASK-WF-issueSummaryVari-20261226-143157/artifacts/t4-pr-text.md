# Task 4: what the pull request text must carry

The four statements the plan requires, then the issue line, then one note on where the request text differs from the plan's wording and why.

## 1. The design

Today's handoff secret cleaner runs first and unchanged, so every removal and every hit it gives today is kept. A new last pass then looks for a secret name (`password`, `passwd`, `pwd`, `passphrase`, `secret`, `secret_key`, `secret_access_key`, `token`, `api_key`, `api-key`, `apikey`, also as the end of a longer name) followed by `=` or `:` and a value of 8 or more characters, replaces what it finds and runs today's cleaner again; this pair repeats at most 3 times, and a text that still matches after the third round becomes `[REDACTED: unscannable]`.

## 2. Limit (i)

A value that one of today's rules cuts only in part keeps its tail, as today.

## 3. The time note

A text with no last-pass hit costs one run of today's cleaner plus one pattern scan (measured: the same as today within noise on lines of 200,000 characters). A text with a last-pass hit costs one more run of today's cleaner per round, at most 3 more. Recorded exception, accepted by the coordinator on 2026-12-26 at 14:37Z: a 200,000-character line without white space that is already slow today (because of today's `url_credentials` pattern) and that also holds a last-pass hit takes about twice today's time. Measured with the final code: 63.4 against 31.4 seconds with a last-pass hit, and 31.8 against 33.7 seconds without one (`./t2-trial.md:34-35`); the plan's earlier measurement was 33.5 against 15.9 seconds. The second run is what keeps the returned text stable; it is not removed.

## 4. Drafts accepted before this change

A handoff run whose draft was accepted before this change can stop at the publish step with exit 4 when the draft holds a form the wider scan now finds.

## The issue line

The plan's wording is one line with no closing word:

```text
Refs IronbellyOrg/IronClaude#1930
```

This file states the plan's line only. The request text itself is written at the submit step, after this plan, under the coordinator's instructions of that step; a difference from this file is named in the request notes there.

## Notes on differences from the plan's wording

- Known limit (k): the plan says that after the names `password`, `passwd` and `pwd` today's password rule removes an unquoted value written straight after a marker. That overstates today's rule in rare forms. The request text uses the narrower true sentence: "After a name other than `password`, `passwd` and `pwd`, an unquoted value written straight after a marker stays in the text. After those three names today's password rule removes it only when the name is written bare (not in quotes, in backticks or in bold) and the marker is the short one, `[REDACTED]`." Reason: the coordinator asked for the narrower sentence wherever the build writes limit (k); the plan text stays as hashed.

## Known limits the request text lists (no more is claimed)

Values that stay in the text, each pinned by a test: (a) after a colon, an unquoted value of 8 to 19 characters with no digit; (b) after a colon, an unquoted value that holds a colon or is directly followed by one; (c) an unquoted value in the form of a call; (d) a quoted value that holds an escaped or doubled quote of its own kind (whole within its first 7 characters, else the part from that quote on); (e) a value under 8 characters; (f) an unquoted value that holds a quote or a backtick (same split as (d)); (g) an unquoted value that starts with `=`, `>` or `~`; (h) a value written after a placeholder and a sign that holds no run of 8 letters or digits; (i) as stated above; (j) after a name today's rules do not cover, a value written on the line after its name and separator (the two line-joining helpers of the publish step and of the stand-in summary now clean again after joining); (k) as stated in the note above. In the evaluation runner, a value under a JSON key in a stream file is found only when the value matches a pattern by itself, as before.
