01f55c7ce82e57a12a4c130d3694f9a92228ba96
family revert-search-partial
defect form: a result list assigned only after a loop whose later step can raise, so an earlier finding is lost
command: grep -n -E 'result.reverted|revert_search' src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
before-output (738c4a4f327cc35fc34832808f7a497ecedf42b5):
1077:def revert_search(reader: Reader, pr: int) -> bool:
1157:            result.reverted = [
1158:                e["pr"] for e in entries if revert_search(reader, e["pr"])
1162:        if result.reverted:
coupled sites: assess, revert_search, test_a_reverted_precedent_is_unusable, test_find_with_a_reverted_precedent_is_unusable
after:
1088:def revert_search(reader: Reader, pr: int) -> bool:
1170:                if revert_search(reader, entry["pr"]):
1171:                    result.reverted.append(entry["pr"])
1174:        if result.reverted:
