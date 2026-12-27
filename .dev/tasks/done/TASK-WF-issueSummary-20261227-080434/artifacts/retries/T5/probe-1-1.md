00d769dedfc12e6c365611df2a8a05c1bb4a678c
families: unmarked-coverage, read-enforcement-claim
defect form: a coverage statement without observed or untested; a sentence that states reading only masked copies as enforced
search: grep -n -E "reads? only|covered|Observed|Untested" docs/developer-guide/auggie-review-secret-scan.md docs/user-guide/commands.md CHANGELOG.md
before: the sentence under the coverage table had no mark; commands.md line 191 said the review reads only masked copies
coupled sites: the Known limits list of the developer page, CHANGELOG.md first entry
after: the sentence is marked observed and untested; commands.md says the review is instructed to read only the copies
