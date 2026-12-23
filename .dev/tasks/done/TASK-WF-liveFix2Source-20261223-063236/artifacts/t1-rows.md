# Rows of the live fixture against the working condition

Condition: the Dispatch is unsettled, or its close time is more than 60 seconds before the last reply.
No row fails it, so no row is asserted as `could not determine` in the first test.

| row | close time | last reply | meets it |
|---|---|---|---|
| ctx_619c7b4324b1 | 2026-12-22T19:16:47.604Z | 2026-12-23T05:33:23.500000+00:00 | yes |
| ctx_ba5b603a7377 | 2026-12-23T03:22:16.256Z | 2026-12-23T05:32:12.800000+00:00 | yes |
| ctx_fbc54b16e216 | unsettled | 2026-12-23T05:32:55.800000+00:00 | yes |
| ctx_932c0a5c01b3 | 2026-12-22T18:48:28.116Z | 2026-12-23T05:27:50.100000+00:00 | yes |
| ctx_85a9c198ade7 | 2026-12-22T19:18:13.750Z | 2026-12-23T05:30:11.400000+00:00 | yes |
| coordinator | no Orca row | 2026-12-23T05:27:13.800000+00:00 | yes (no Dispatch) |
| ctx_addfe297e8ef | 2026-12-22T19:44:38.630Z | 2026-12-23T05:32:29.500000+00:00 | yes |
| ctx_d13c6c957047 | 2026-12-22T19:45:20.294Z | 2026-12-23T05:32:03.600000+00:00 | yes |
| ctx_5030c27893af | 2026-12-22T02:06:15.308Z | 2026-12-23T05:32:23.400000+00:00 | yes |
| ctx_eb2b6f03ca61 | 2026-12-23T01:40:44.548Z | 2026-12-23T05:29:07.500000+00:00 | yes |
| pane-moved | no Orca row | 2026-12-23T05:32:25.700000+00:00 | yes (no Dispatch) |
| ctx_1a34e02ad310 | 2026-12-22T10:57:04.557Z | 2026-12-23T05:33:18.400000+00:00 | yes |
