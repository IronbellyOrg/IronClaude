# How exclusions work in a complexity evaluation

Status: proposed policy, not a report of an evaluation.

## When an exclusion applies

An exclusion leaves a case out of scoring. It does not erase the case or make it available for tuning.

The team must decide which cases are eligible before it sees predictions. If the evaluation permits exclusions, the person responsible for the test data must verify a separately approved, fixed record of those decisions. Only cases named in that record may be excluded. A related case is not automatically excluded.

An exclusion applies both when an issue is filed and when it is claimed. For the remaining cases, check eligibility separately at each stage. Once the eligible list is fixed, a missing answer, a failed reading or a wrong prediction cannot justify dropping or replacing a case. It stays in the total for each stage where it was eligible.

## How to verify the evaluation list

- Check the original decision record against a digital fingerprint kept separately from both the record and the evaluation list. If a required record is missing, unreadable or changed, stop.
- Compare the excluded entries with the approved record by exact identity, not by total. A list that swaps one case for another is invalid even if its size stays the same. Stop on any missing, extra or duplicate entry.
- Compare every rebuild with the last trusted list. Keep excluded cases separate from scored cases and development data. Continue checking whether anyone involved in the study saw them, since that can affect related work.

If a check fails, preserve the records and withhold the list from use. Do not repair the discrepancy by silently changing membership.

## What stays private

Keep the decision record, case details, reasons and totals in the private audit record. Before publishing an explanation, check it against earlier public material. Omit anything that would let a reader identify cases or infer the size of a group, including totals that can be compared by subtraction.
