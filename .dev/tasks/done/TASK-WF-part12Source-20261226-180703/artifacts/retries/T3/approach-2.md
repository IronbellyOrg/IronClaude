dad3572f0d7d0df68a7fba42a07197ee19940e98
Implementer claims (not facts), attempts 1 and 2 of T3:
- Added five bullets to the unreleased part 05 entry of CHANGELOG.md, after its seventh bullet; nothing else in the file changed.
- The first part 12 bullet lists what stays readable in the re-register line, says that anything else is shown as three stars, and ends with the known limit.
- Attempt 1 copied the known-limit sentence from the plan (and from the docstring of `_older_registration_text`); the review found that it says more is shown than the code shows (F1.1).
- Attempt 2 (one fix pass) reworded the sentence in the changelog and in the docstring: program name made only of letters, digits, `_`, `.`, `-`; version that starts with a digit. It left out that the version must also be made only of letters, digits, `.`, `+` and `-` (F2.1).
