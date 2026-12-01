f9cfe9a6fe9abbbf534b7044d49e5dfef5b6c5ea
family readme-local-scope
defect form: README states a local-only rule broader than the plan (transcript-derived data of public repositories is committed).
search: grep -n -i -E "local|transcript" .dev/estimation/README.md
before:
14:## Local only (never committed)
16:Everything under `local/` is excluded by `.gitignore`. It holds per-record data of any repository that is not public, raw JSON of such repositories, and everything derived from session transcripts (transcripts are private to this host). Committed files for a non-public repository hold counts and distributions only.
23:- No message text is ever read from a transcript.
coupled sites: README 'Local only' section and the dataset/ bullet (same rule); policy.json has no such text.
after:
14:## Local only (never committed)
16:Everything under `local/` is excluded by `.gitignore`. It holds per-record data of any repository that is not public, raw JSON of such repositories, and the session-transcript interval and coverage files (transcripts are private to this host). Per-record active hours and table figures of public repositories are committed under `dataset/<snapshot id>/`. Committed files for a non-public repository hold counts and distributions only.
23:- No message text is ever read from a transcript.
