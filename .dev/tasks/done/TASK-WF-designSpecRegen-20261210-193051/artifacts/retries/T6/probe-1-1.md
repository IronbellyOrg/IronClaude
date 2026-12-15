18cea67617b1ad9b325529d34b9999a9d1567bf8
## family crit-b-filter-claim
defect form: a criterion (b) row marked "confirmed by this run" whose evidence passes through the observer's own row filtering, so it cannot show the Orca behaviour the row names.
command: grep -n -F 'confirmed by this run' .dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md
before:
171 (:33, direct check reads: envelope and row keys), 172 (:34, R3 observe read: DEFECT), 175 (:37, ids of question rows across reads: not affected by the type filter), 180 (:47, fresh id also present in direct reads chk1 and chk2), 184 (:51, direct reads only), 193 (:60, agent observe reads finished OK: not affected by the type filter)
coupled sites: the closing count line at .dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md:212 names :34 among the settled rows.
after:
171:| `:33` | Envelope and message row k
175:| `:37` | `message.id` unique on the
180:| `:47` | Whether `check --all` cons
184:| `:51` | Meaning of `delivered_at` 
193:| `:60` | Per-call timeout value | c
212:Gaps for criterion (b): none from th
