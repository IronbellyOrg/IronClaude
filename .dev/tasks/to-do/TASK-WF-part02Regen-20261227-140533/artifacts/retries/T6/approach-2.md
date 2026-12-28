Implementer claims (A1 plus one fix pass):
- core.in_repo routes each .dev path to the .dev repository; clean.py searches both repositories (AC1-AC4).
- cli._root steps up from .dev and refuses an unfetched one (AC5, AC6).
- Fix pass: submodule form in the usage page and a second summary header (AC8). The header is chosen only for a new file, which F2.1 shows is not enough.
