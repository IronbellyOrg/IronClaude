32614b38d8e308894dc096c9375fbe9cd8bbb80e tree=96403fc7440a6a24296f0aafd06c5f30eca3c0c3
T12.AC1 unmet (F3.1): T12.AC1@.dev/estimation/evidence/findings.md:20, :383-384, :485-489
T12.AC2 met: T12.AC2@.dev/estimation/evidence/findings.md:164-186, :198-213 (the text never says outright that the other 16 features cannot be placed on the measured side)
T12.AC3 met: T12.AC3@.dev/estimation/evidence/findings.md:220-305
T12.AC4 unmet (F3.1): T12.AC4@.dev/estimation/evidence/findings.md:313-527 (the per-class figures and step ratios are present, with n-only classes at :328-366, but the Thin column is wrong for some rows)
T12.AC5 met: T12.AC5@.dev/estimation/evidence/findings.md:536-591, :598-615, :618-619
F3.1 sev=blocking trigger=B1 ac=T12.AC1 at=.dev/estimation/evidence/findings.md:485 anchor="states its thin status at the illustration floors 5, 10 and 15" chk=y,n,n,n family=ac1-thin-basis fix=In the generator, add a "Thin status of n" column to each copied class table, computed as `tb.flag(n, floors)` for the class n. Relabel the existing Thin column as the ratio's status (smaller of the two n). Update the sentence at `findings.md:368` to say so, then re-run figures, render and check. covers="Every figure in `findings.md` states n ... and states its thin status" first=A3 origin=new: In the class tables of "How projected time varies with complexity", the Thin column holds the status of the step ratio (smaller of the two n), not of the p50 and p75 printed beside n. That puts a wrong status on printed figures. Ten rows print a p50 and p75 from n of 3 or more but say "n only", which `findings.md:20` defines as n of 2 or less with no quantile printed: 383, 384, 405, 406, 444 (n 4, 4, 6, 6, 8) and 485-489 (n 16, 16, 3, 3, 3; for example `| complex | elapsed hours at merge | 16 | 15.301 | 27.293 | not-complex | 2 | n only | n only |`). Other rows state a ratio status that is not the status of their n. At `findings.md:410`, n 10 says "thin at 10, 15" although n 10 is thin only at 15. The p50 and p75 thin status at the floors 5, 10 and 15 is therefore missing or wrong for these rows. It is the same in the n-only-labelled rows of the second family.
F1.1 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F2.4 resolved
F3.1 resolved
