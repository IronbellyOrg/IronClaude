1694f1d7a799cd0b24918dc7cdaf758c07401b92

## family: distinct-seat-claim
- Defect form: a seat rule stated without the distinct-seat setting that changes the second copy.
- Search: grep -n -E 'fixed seat|resolves to one|is accepted|first model' on fallback-decision.md
- Before: the lines below. Coupled sites: the seat rule and the accepted-template sentence.
before:
11:| Setup | Consistent items | Seats | Median tokens (frozen count) | Median s | Tiers whose single fixed seat returns it from a plain `panel resolve` (gateway, packaged tier file, nothing excluded) 
30:- `review-grader-evaluated.json` lists all five passing setups. A caller's template that resolves to one of them, with no stand-in seat and another family than the judges, is accepted. `tiers` in t
34:In the `gateway` environment: A fixed seat returns the first model in its tier's list whose family is not a judge's family. The families of all judges given are excluded together, so a tier can ret
after:
11:| Setup | Consistent items | Seats | Median tokens (frozen count) | Median s | Tiers whose single fixed seat returns it from a plain `panel resolve` (gateway, packaged tier file, nothing excluded) 
34:In the `gateway` environment: under `panel grader`, the first copy of a fixed seat returns the first model in its tier's list whose family is not a judge's family. The families of all judges given 
