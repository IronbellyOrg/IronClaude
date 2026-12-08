# Class table of snapshot 4ee616f7a807

This table is built from the 55 records of public repositories of the snapshot; 7 records of non-public repositories are not in it, because a quantile of a class with one non-public record would expose that record, and their figures stay in local files that are never committed. 7 records have authoritative active hours (transcript coverage complete) and 48 have elapsed time only. Elapsed hours are reported at both clock ends: at merge (start to the merge of the last linked pull request, n 48) and at close (start to the close of the issue, n 55).

Every quantile is the nearest-rank element floor((n-1)p) of the sorted list, for p25, p50 and p75, beside the minimum and maximum. Idle thresholds (300, 900, 1800 s) are illustrations of owner value O-1, shown side by side and not chosen. The floors 5, 10, 15 are an illustration of owner value O-3; no floor is applied. A class with n of 2 or less is printed as `n only`. Report figures are rounded to three decimals; table.json holds six.

## Sample sizes and thin classes

### issue type plus recorded complexity word

| Class | Records | n active hours | n elapsed at merge | n elapsed at close |
| --- | --- | --- | --- | --- |
| Bug / simple | 1 | 0 | 1 | 1 |
| Bug / medium | 4 | 1 | 4 | 4 |
| Bug / complex | 3 | 1 | 3 | 3 |
| Feature / simple | 2 | 0 | 2 | 2 |
| Feature / medium | 6 | 1 | 6 | 6 |
| Feature / complex | 11 | 2 | 10 | 11 |
| Task / simple | 2 | 0 | 2 | 2 |
| Task / medium | 1 | 0 | 1 | 1 |
| no type / simple | 5 | 0 | 0 | 5 |
| no type / medium | 8 | 1 | 8 | 8 |
| no type / complex | 12 | 1 | 11 | 12 |
| all types / simple | 10 | 0 | 5 | 10 |
| all types / medium | 19 | 3 | 19 | 19 |
| all types / complex | 26 | 4 | 24 | 26 |

- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium; no type / simple
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium
- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium; all types / simple
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple
- Classes named `n only` (n of 2 or less; no quantiles are printed for them):
  - by n of active hours (complete coverage): Bug / simple (n 0); Bug / medium (n 1); Bug / complex (n 1); Feature / simple (n 0); Feature / medium (n 1); Feature / complex (n 2); Task / simple (n 0); Task / medium (n 0); no type / simple (n 0); no type / medium (n 1); no type / complex (n 1); all types / simple (n 0)
  - by n of elapsed hours at merge: Bug / simple (n 1); Feature / simple (n 2); Task / simple (n 2); Task / medium (n 1); no type / simple (n 0)
  - by n of elapsed hours at close: Bug / simple (n 1); Feature / simple (n 2); Task / simple (n 2); Task / medium (n 1)

### issue type plus complex or not complex

| Class | Records | n active hours | n elapsed at merge | n elapsed at close |
| --- | --- | --- | --- | --- |
| Bug / not-complex | 3 | 1 | 3 | 3 |
| Bug / complex | 5 | 1 | 5 | 5 |
| Feature / not-complex | 2 | 0 | 2 | 2 |
| Feature / complex | 16 | 3 | 16 | 16 |
| Feature / no-paths | 1 | 0 | 0 | 1 |
| Task / complex | 3 | 0 | 3 | 3 |
| no type / not-complex | 7 | 0 | 5 | 7 |
| no type / complex | 14 | 1 | 14 | 14 |
| no type / no-paths | 4 | 1 | 0 | 4 |
| all types / not-complex | 12 | 1 | 10 | 12 |
| all types / complex | 38 | 5 | 38 | 38 |

- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex
  - by n of elapsed hours at merge: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
  - by n of elapsed hours at close: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex; all types / complex
  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex; all types / complex
  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex
  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex
- Classes named `n only` (n of 2 or less; no quantiles are printed for them):
  - by n of active hours (complete coverage): Bug / not-complex (n 1); Bug / complex (n 1); Feature / not-complex (n 0); Feature / no-paths (n 0); Task / complex (n 0); no type / not-complex (n 0); no type / complex (n 1); no type / no-paths (n 1); all types / not-complex (n 1)
  - by n of elapsed hours at merge: Feature / not-complex (n 2); Feature / no-paths (n 0); no type / no-paths (n 0)
  - by n of elapsed hours at close: Feature / not-complex (n 2); Feature / no-paths (n 1)

## Elapsed hours and active hours per class

### issue type plus recorded complexity word

| Class | Figure | n | p25 | p50 | p75 | min | max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / simple | elapsed hours at merge | 1 | n only | - | - | - | - |
| Bug / simple | elapsed hours at close | 1 | n only | - | - | - | - |
| Bug / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
| Bug / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
| Bug / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| Bug / medium | elapsed hours at merge | 4 | 0.800 | 15.928 | 35.773 | 0.800 | 36.930 |
| Bug / medium | elapsed hours at close | 4 | 0.800 | 15.929 | 36.931 | 0.800 | 38.403 |
| Bug / medium | active hours, idle 300 s | 1 | n only | - | - | - | - |
| Bug / medium | active hours, idle 900 s | 1 | n only | - | - | - | - |
| Bug / medium | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| Bug / complex | elapsed hours at merge | 3 | 1.854 | 10.651 | 10.651 | 1.854 | 24.772 |
| Bug / complex | elapsed hours at close | 3 | 1.855 | 14.755 | 14.755 | 1.855 | 24.772 |
| Bug / complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
| Bug / complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
| Bug / complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| Feature / simple | elapsed hours at merge | 2 | n only | - | - | - | - |
| Feature / simple | elapsed hours at close | 2 | n only | - | - | - | - |
| Feature / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
| Feature / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
| Feature / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| Feature / medium | elapsed hours at merge | 6 | 4.567 | 5.674 | 8.681 | 3.946 | 27.662 |
| Feature / medium | elapsed hours at close | 6 | 6.731 | 8.681 | 10.464 | 3.947 | 23.191 |
| Feature / medium | active hours, idle 300 s | 1 | n only | - | - | - | - |
| Feature / medium | active hours, idle 900 s | 1 | n only | - | - | - | - |
| Feature / medium | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| Feature / complex | elapsed hours at merge | 10 | 10.455 | 19.551 | 24.731 | 4.310 | 40.551 |
| Feature / complex | elapsed hours at close | 11 | 8.651 | 16.378 | 24.261 | 4.310 | 74.165 |
| Feature / complex | active hours, idle 300 s | 2 | n only | - | - | - | - |
| Feature / complex | active hours, idle 900 s | 2 | n only | - | - | - | - |
| Feature / complex | active hours, idle 1800 s | 2 | n only | - | - | - | - |
| Task / simple | elapsed hours at merge | 2 | n only | - | - | - | - |
| Task / simple | elapsed hours at close | 2 | n only | - | - | - | - |
| Task / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
| Task / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
| Task / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| Task / medium | elapsed hours at merge | 1 | n only | - | - | - | - |
| Task / medium | elapsed hours at close | 1 | n only | - | - | - | - |
| Task / medium | active hours, idle 300 s | 0 | n only | - | - | - | - |
| Task / medium | active hours, idle 900 s | 0 | n only | - | - | - | - |
| Task / medium | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| no type / simple | elapsed hours at merge | 0 | n only | - | - | - | - |
| no type / simple | elapsed hours at close | 5 | 0.495 | 0.880 | 0.880 | 0.040 | 15.161 |
| no type / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
| no type / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
| no type / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| no type / medium | elapsed hours at merge | 8 | 4.035 | 8.128 | 11.188 | 1.660 | 18.067 |
| no type / medium | elapsed hours at close | 8 | 4.035 | 8.128 | 13.761 | 1.660 | 27.566 |
| no type / medium | active hours, idle 300 s | 1 | n only | - | - | - | - |
| no type / medium | active hours, idle 900 s | 1 | n only | - | - | - | - |
| no type / medium | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| no type / complex | elapsed hours at merge | 11 | 7.076 | 12.732 | 21.577 | 3.202 | 49.972 |
| no type / complex | elapsed hours at close | 12 | 8.697 | 16.370 | 49.972 | 3.202 | 373.069 |
| no type / complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
| no type / complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
| no type / complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| all types / simple | elapsed hours at merge | 5 | 9.745 | 10.577 | 14.634 | 6.663 | 46.667 |
| all types / simple | elapsed hours at close | 10 | 0.880 | 6.664 | 10.578 | 0.040 | 54.358 |
| all types / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
| all types / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
| all types / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| all types / medium | elapsed hours at merge | 19 | 4.035 | 8.681 | 17.784 | 0.800 | 36.930 |
| all types / medium | elapsed hours at close | 19 | 4.035 | 10.464 | 17.784 | 0.800 | 38.403 |
| all types / medium | active hours, idle 300 s | 3 | 3.479 | 4.284 | 4.284 | 3.479 | 4.337 |
| all types / medium | active hours, idle 900 s | 3 | 4.054 | 5.080 | 5.080 | 4.054 | 5.154 |
| all types / medium | active hours, idle 1800 s | 3 | 4.534 | 5.580 | 5.580 | 4.534 | 6.043 |
| all types / complex | elapsed hours at merge | 24 | 7.076 | 15.301 | 24.772 | 1.854 | 49.972 |
| all types / complex | elapsed hours at close | 26 | 8.697 | 16.370 | 43.804 | 1.855 | 373.069 |
| all types / complex | active hours, idle 300 s | 4 | 0.234 | 1.442 | 4.861 | 0.234 | 14.372 |
| all types / complex | active hours, idle 900 s | 4 | 0.401 | 1.646 | 6.737 | 0.401 | 15.566 |
| all types / complex | active hours, idle 1800 s | 4 | 0.651 | 1.854 | 7.339 | 0.651 | 16.419 |

### issue type plus complex or not complex

| Class | Figure | n | p25 | p50 | p75 | min | max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / not-complex | elapsed hours at merge | 3 | 15.928 | 36.930 | 36.930 | 15.928 | 46.667 |
| Bug / not-complex | elapsed hours at close | 3 | 15.929 | 36.931 | 36.931 | 15.929 | 54.358 |
| Bug / not-complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
| Bug / not-complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
| Bug / not-complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| Bug / complex | elapsed hours at merge | 5 | 1.854 | 10.651 | 24.772 | 0.800 | 35.773 |
| Bug / complex | elapsed hours at close | 5 | 1.855 | 14.755 | 24.772 | 0.800 | 38.403 |
| Bug / complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
| Bug / complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
| Bug / complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| Feature / not-complex | elapsed hours at merge | 2 | n only | - | - | - | - |
| Feature / not-complex | elapsed hours at close | 2 | n only | - | - | - | - |
| Feature / not-complex | active hours, idle 300 s | 0 | n only | - | - | - | - |
| Feature / not-complex | active hours, idle 900 s | 0 | n only | - | - | - | - |
| Feature / not-complex | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| Feature / complex | elapsed hours at merge | 16 | 6.663 | 15.301 | 27.293 | 4.310 | 40.551 |
| Feature / complex | elapsed hours at close | 16 | 6.731 | 15.487 | 23.191 | 4.310 | 74.165 |
| Feature / complex | active hours, idle 300 s | 3 | 3.479 | 4.861 | 4.861 | 3.479 | 14.372 |
| Feature / complex | active hours, idle 900 s | 3 | 4.054 | 6.737 | 6.737 | 4.054 | 15.566 |
| Feature / complex | active hours, idle 1800 s | 3 | 4.534 | 7.339 | 7.339 | 4.534 | 16.419 |
| Feature / no-paths | elapsed hours at merge | 0 | n only | - | - | - | - |
| Feature / no-paths | elapsed hours at close | 1 | n only | - | - | - | - |
| Feature / no-paths | active hours, idle 300 s | 0 | n only | - | - | - | - |
| Feature / no-paths | active hours, idle 900 s | 0 | n only | - | - | - | - |
| Feature / no-paths | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| Task / complex | elapsed hours at merge | 3 | 2.706 | 9.745 | 9.745 | 2.706 | 10.577 |
| Task / complex | elapsed hours at close | 3 | 2.893 | 9.745 | 9.745 | 2.893 | 10.578 |
| Task / complex | active hours, idle 300 s | 0 | n only | - | - | - | - |
| Task / complex | active hours, idle 900 s | 0 | n only | - | - | - | - |
| Task / complex | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| no type / not-complex | elapsed hours at merge | 5 | 8.128 | 17.784 | 18.067 | 4.035 | 30.234 |
| no type / not-complex | elapsed hours at close | 7 | 0.880 | 8.128 | 17.784 | 0.880 | 373.069 |
| no type / not-complex | active hours, idle 300 s | 0 | n only | - | - | - | - |
| no type / not-complex | active hours, idle 900 s | 0 | n only | - | - | - | - |
| no type / not-complex | active hours, idle 1800 s | 0 | n only | - | - | - | - |
| no type / complex | elapsed hours at merge | 14 | 6.548 | 9.267 | 12.732 | 1.660 | 49.972 |
| no type / complex | elapsed hours at close | 14 | 6.548 | 10.720 | 43.810 | 1.660 | 239.838 |
| no type / complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
| no type / complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
| no type / complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| no type / no-paths | elapsed hours at merge | 0 | n only | - | - | - | - |
| no type / no-paths | elapsed hours at close | 4 | 0.040 | 0.495 | 8.697 | 0.040 | 15.161 |
| no type / no-paths | active hours, idle 300 s | 1 | n only | - | - | - | - |
| no type / no-paths | active hours, idle 900 s | 1 | n only | - | - | - | - |
| no type / no-paths | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| all types / not-complex | elapsed hours at merge | 10 | 5.674 | 15.928 | 18.067 | 3.946 | 46.667 |
| all types / not-complex | elapsed hours at close | 12 | 3.947 | 10.464 | 27.566 | 0.880 | 373.069 |
| all types / not-complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
| all types / not-complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
| all types / not-complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
| all types / complex | elapsed hours at merge | 38 | 6.548 | 10.651 | 21.577 | 0.800 | 49.972 |
| all types / complex | elapsed hours at close | 38 | 6.664 | 13.761 | 24.261 | 0.800 | 239.838 |
| all types / complex | active hours, idle 300 s | 5 | 3.479 | 4.337 | 4.861 | 1.442 | 14.372 |
| all types / complex | active hours, idle 900 s | 5 | 4.054 | 5.080 | 6.737 | 1.646 | 15.566 |
| all types / complex | active hours, idle 1800 s | 5 | 4.534 | 5.580 | 7.339 | 1.854 | 16.419 |

## How time varies with complexity

Each row gives the p50 and p75 of one figure of a complexity class beside n, and the ratio of its p50 to the p50 of the next-lower complexity class of the same issue type, with both n. A row is thin at a floor when the smaller of its two n is below it.

### issue type plus recorded complexity word

#### Bug

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 1 | n only | n only | - | - | - | n only |
| simple | elapsed hours at close | 1 | n only | n only | - | - | - | n only |
| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
| medium | elapsed hours at merge | 4 | 15.928 | 35.773 | simple | 1 | n only | n only |
| medium | elapsed hours at close | 4 | 15.929 | 36.931 | simple | 1 | n only | n only |
| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
| complex | elapsed hours at merge | 3 | 10.651 | 10.651 | medium | 4 | 0.669 | thin at 5, 10, 15 |
| complex | elapsed hours at close | 3 | 14.755 | 14.755 | medium | 4 | 0.926 | thin at 5, 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | medium | 1 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | medium | 1 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | medium | 1 | n only | n only |

#### Feature

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
| simple | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
| medium | elapsed hours at merge | 6 | 5.674 | 8.681 | simple | 2 | n only | n only |
| medium | elapsed hours at close | 6 | 8.681 | 10.464 | simple | 2 | n only | n only |
| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
| complex | elapsed hours at merge | 10 | 19.551 | 24.731 | medium | 6 | 3.445 | thin at 10, 15 |
| complex | elapsed hours at close | 11 | 16.378 | 24.261 | medium | 6 | 1.887 | thin at 10, 15 |
| complex | active hours, idle 300 s | 2 | n only | n only | medium | 1 | n only | n only |
| complex | active hours, idle 900 s | 2 | n only | n only | medium | 1 | n only | n only |
| complex | active hours, idle 1800 s | 2 | n only | n only | medium | 1 | n only | n only |

#### Task

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
| simple | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
| medium | elapsed hours at merge | 1 | n only | n only | simple | 2 | n only | n only |
| medium | elapsed hours at close | 1 | n only | n only | simple | 2 | n only | n only |
| medium | active hours, idle 300 s | 0 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 900 s | 0 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 1800 s | 0 | n only | n only | simple | 0 | n only | n only |

#### no type

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 0 | n only | n only | - | - | - | n only |
| simple | elapsed hours at close | 5 | 0.880 | 0.880 | - | - | - | thin at 10, 15 |
| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
| medium | elapsed hours at merge | 8 | 8.128 | 11.188 | simple | 0 | n only | n only |
| medium | elapsed hours at close | 8 | 8.128 | 13.761 | simple | 5 | 9.239 | thin at 10, 15 |
| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
| complex | elapsed hours at merge | 11 | 12.732 | 21.577 | medium | 8 | 1.567 | thin at 10, 15 |
| complex | elapsed hours at close | 12 | 16.370 | 49.972 | medium | 8 | 2.014 | thin at 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | medium | 1 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | medium | 1 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | medium | 1 | n only | n only |

#### all types

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 5 | 10.577 | 14.634 | - | - | - | thin at 10, 15 |
| simple | elapsed hours at close | 10 | 6.664 | 10.578 | - | - | - | thin at 15 |
| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
| medium | elapsed hours at merge | 19 | 8.681 | 17.784 | simple | 5 | 0.821 | thin at 10, 15 |
| medium | elapsed hours at close | 19 | 10.464 | 17.784 | simple | 10 | 1.570 | thin at 15 |
| medium | active hours, idle 300 s | 3 | 4.284 | 4.284 | simple | 0 | n only | n only |
| medium | active hours, idle 900 s | 3 | 5.080 | 5.080 | simple | 0 | n only | n only |
| medium | active hours, idle 1800 s | 3 | 5.580 | 5.580 | simple | 0 | n only | n only |
| complex | elapsed hours at merge | 24 | 15.301 | 24.772 | medium | 19 | 1.763 | not thin |
| complex | elapsed hours at close | 26 | 16.370 | 43.804 | medium | 19 | 1.564 | not thin |
| complex | active hours, idle 300 s | 4 | 1.442 | 4.861 | medium | 3 | 0.337 | thin at 5, 10, 15 |
| complex | active hours, idle 900 s | 4 | 1.646 | 6.737 | medium | 3 | 0.324 | thin at 5, 10, 15 |
| complex | active hours, idle 1800 s | 4 | 1.854 | 7.339 | medium | 3 | 0.332 | thin at 5, 10, 15 |

### issue type plus complex or not complex

#### Bug

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 3 | 36.930 | 36.930 | - | - | - | thin at 5, 10, 15 |
| not-complex | elapsed hours at close | 3 | 36.931 | 36.931 | - | - | - | thin at 5, 10, 15 |
| not-complex | active hours, idle 300 s | 1 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 900 s | 1 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 1800 s | 1 | n only | n only | - | - | - | n only |
| complex | elapsed hours at merge | 5 | 10.651 | 24.772 | not-complex | 3 | 0.288 | thin at 5, 10, 15 |
| complex | elapsed hours at close | 5 | 14.755 | 24.772 | not-complex | 3 | 0.400 | thin at 5, 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | not-complex | 1 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | not-complex | 1 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | not-complex | 1 | n only | n only |

#### Feature

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
| not-complex | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
| complex | elapsed hours at merge | 16 | 15.301 | 27.293 | not-complex | 2 | n only | n only |
| complex | elapsed hours at close | 16 | 15.487 | 23.191 | not-complex | 2 | n only | n only |
| complex | active hours, idle 300 s | 3 | 4.861 | 4.861 | not-complex | 0 | n only | n only |
| complex | active hours, idle 900 s | 3 | 6.737 | 6.737 | not-complex | 0 | n only | n only |
| complex | active hours, idle 1800 s | 3 | 7.339 | 7.339 | not-complex | 0 | n only | n only |
| no-paths | elapsed hours at merge | 0 | n only | n only | - | - | - | n only |
| no-paths | elapsed hours at close | 1 | n only | n only | - | - | - | n only |
| no-paths | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| no-paths | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| no-paths | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |

#### Task

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| complex | elapsed hours at merge | 3 | 9.745 | 9.745 | - | - | - | thin at 5, 10, 15 |
| complex | elapsed hours at close | 3 | 9.745 | 9.745 | - | - | - | thin at 5, 10, 15 |
| complex | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| complex | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| complex | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |

#### no type

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 5 | 17.784 | 18.067 | - | - | - | thin at 10, 15 |
| not-complex | elapsed hours at close | 7 | 8.128 | 17.784 | - | - | - | thin at 10, 15 |
| not-complex | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
| complex | elapsed hours at merge | 14 | 9.267 | 12.732 | not-complex | 5 | 0.521 | thin at 10, 15 |
| complex | elapsed hours at close | 14 | 10.720 | 43.810 | not-complex | 7 | 1.319 | thin at 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | not-complex | 0 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | not-complex | 0 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | not-complex | 0 | n only | n only |
| no-paths | elapsed hours at merge | 0 | n only | n only | - | - | - | n only |
| no-paths | elapsed hours at close | 4 | 0.495 | 8.697 | - | - | - | thin at 5, 10, 15 |
| no-paths | active hours, idle 300 s | 1 | n only | n only | - | - | - | n only |
| no-paths | active hours, idle 900 s | 1 | n only | n only | - | - | - | n only |
| no-paths | active hours, idle 1800 s | 1 | n only | n only | - | - | - | n only |

#### all types

| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 10 | 15.928 | 18.067 | - | - | - | thin at 15 |
| not-complex | elapsed hours at close | 12 | 10.464 | 27.566 | - | - | - | thin at 15 |
| not-complex | active hours, idle 300 s | 1 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 900 s | 1 | n only | n only | - | - | - | n only |
| not-complex | active hours, idle 1800 s | 1 | n only | n only | - | - | - | n only |
| complex | elapsed hours at merge | 38 | 10.651 | 21.577 | not-complex | 10 | 0.669 | thin at 15 |
| complex | elapsed hours at close | 38 | 13.761 | 24.261 | not-complex | 12 | 1.315 | thin at 15 |
| complex | active hours, idle 300 s | 5 | 4.337 | 4.861 | not-complex | 1 | n only | n only |
| complex | active hours, idle 900 s | 5 | 5.080 | 6.737 | not-complex | 1 | n only | n only |
| complex | active hours, idle 1800 s | 5 | 5.580 | 7.339 | not-complex | 1 | n only | n only |

## Overhead on top of working time

Overhead is time outside active time: waiting for a human reply, interruptions and downtime between sessions. It is measured only for records with complete coverage, never folded into active hours, and n is given beside each figure. Other idle time is not overhead and is not in this table. UNVERIFIED: a long wait for a tool can be counted as a human wait, because message content may not be read. A share is the overhead hours divided by the active hours of the same record, so a record with zero active hours has no share (its n is lower).

### issue type plus recorded complexity word

| Class | Idle seconds | Figure | n | p25 | p50 | p75 | min | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / medium | 300 | human wait hours | 1 | n only | - | - | - | - |
| Bug / medium | 300 | interruption hours | 1 | n only | - | - | - | - |
| Bug / medium | 300 | downtime hours | 1 | n only | - | - | - | - |
| Bug / medium | 300 | overhead hours | 1 | n only | - | - | - | - |
| Bug / medium | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / medium | 900 | human wait hours | 1 | n only | - | - | - | - |
| Bug / medium | 900 | interruption hours | 1 | n only | - | - | - | - |
| Bug / medium | 900 | downtime hours | 1 | n only | - | - | - | - |
| Bug / medium | 900 | overhead hours | 1 | n only | - | - | - | - |
| Bug / medium | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / medium | 1800 | human wait hours | 1 | n only | - | - | - | - |
| Bug / medium | 1800 | interruption hours | 1 | n only | - | - | - | - |
| Bug / medium | 1800 | downtime hours | 1 | n only | - | - | - | - |
| Bug / medium | 1800 | overhead hours | 1 | n only | - | - | - | - |
| Bug / medium | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / complex | 300 | human wait hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | interruption hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | downtime hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | overhead hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / complex | 900 | human wait hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | interruption hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | downtime hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | overhead hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Feature / medium | 300 | human wait hours | 1 | n only | - | - | - | - |
| Feature / medium | 300 | interruption hours | 1 | n only | - | - | - | - |
| Feature / medium | 300 | downtime hours | 1 | n only | - | - | - | - |
| Feature / medium | 300 | overhead hours | 1 | n only | - | - | - | - |
| Feature / medium | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Feature / medium | 900 | human wait hours | 1 | n only | - | - | - | - |
| Feature / medium | 900 | interruption hours | 1 | n only | - | - | - | - |
| Feature / medium | 900 | downtime hours | 1 | n only | - | - | - | - |
| Feature / medium | 900 | overhead hours | 1 | n only | - | - | - | - |
| Feature / medium | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Feature / medium | 1800 | human wait hours | 1 | n only | - | - | - | - |
| Feature / medium | 1800 | interruption hours | 1 | n only | - | - | - | - |
| Feature / medium | 1800 | downtime hours | 1 | n only | - | - | - | - |
| Feature / medium | 1800 | overhead hours | 1 | n only | - | - | - | - |
| Feature / medium | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Feature / complex | 300 | human wait hours | 2 | n only | - | - | - | - |
| Feature / complex | 300 | interruption hours | 2 | n only | - | - | - | - |
| Feature / complex | 300 | downtime hours | 2 | n only | - | - | - | - |
| Feature / complex | 300 | overhead hours | 2 | n only | - | - | - | - |
| Feature / complex | 300 | overhead share (overhead / active hours) | 2 | n only | - | - | - | - |
| Feature / complex | 900 | human wait hours | 2 | n only | - | - | - | - |
| Feature / complex | 900 | interruption hours | 2 | n only | - | - | - | - |
| Feature / complex | 900 | downtime hours | 2 | n only | - | - | - | - |
| Feature / complex | 900 | overhead hours | 2 | n only | - | - | - | - |
| Feature / complex | 900 | overhead share (overhead / active hours) | 2 | n only | - | - | - | - |
| Feature / complex | 1800 | human wait hours | 2 | n only | - | - | - | - |
| Feature / complex | 1800 | interruption hours | 2 | n only | - | - | - | - |
| Feature / complex | 1800 | downtime hours | 2 | n only | - | - | - | - |
| Feature / complex | 1800 | overhead hours | 2 | n only | - | - | - | - |
| Feature / complex | 1800 | overhead share (overhead / active hours) | 2 | n only | - | - | - | - |
| no type / medium | 300 | human wait hours | 1 | n only | - | - | - | - |
| no type / medium | 300 | interruption hours | 1 | n only | - | - | - | - |
| no type / medium | 300 | downtime hours | 1 | n only | - | - | - | - |
| no type / medium | 300 | overhead hours | 1 | n only | - | - | - | - |
| no type / medium | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / medium | 900 | human wait hours | 1 | n only | - | - | - | - |
| no type / medium | 900 | interruption hours | 1 | n only | - | - | - | - |
| no type / medium | 900 | downtime hours | 1 | n only | - | - | - | - |
| no type / medium | 900 | overhead hours | 1 | n only | - | - | - | - |
| no type / medium | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / medium | 1800 | human wait hours | 1 | n only | - | - | - | - |
| no type / medium | 1800 | interruption hours | 1 | n only | - | - | - | - |
| no type / medium | 1800 | downtime hours | 1 | n only | - | - | - | - |
| no type / medium | 1800 | overhead hours | 1 | n only | - | - | - | - |
| no type / medium | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / complex | 300 | human wait hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | interruption hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | downtime hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | overhead hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / complex | 900 | human wait hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | interruption hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | downtime hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | overhead hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| all types / medium | 300 | human wait hours | 3 | 1.024 | 1.233 | 1.233 | 1.024 | 2.055 |
| all types / medium | 300 | interruption hours | 3 | 0.000 | 4.655 | 4.655 | 0.000 | 6.011 |
| all types / medium | 300 | downtime hours | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 25.316 |
| all types / medium | 300 | overhead hours | 3 | 1.024 | 6.710 | 6.710 | 1.024 | 32.560 |
| all types / medium | 300 | overhead share (overhead / active hours) | 3 | 0.294 | 1.547 | 1.547 | 0.294 | 7.601 |
| all types / medium | 900 | human wait hours | 3 | 0.480 | 0.752 | 0.752 | 0.480 | 1.588 |
| all types / medium | 900 | interruption hours | 3 | 0.000 | 4.488 | 4.488 | 0.000 | 5.844 |
| all types / medium | 900 | downtime hours | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 25.149 |
| all types / medium | 900 | overhead hours | 3 | 0.480 | 6.076 | 6.076 | 0.480 | 31.746 |
| all types / medium | 900 | overhead share (overhead / active hours) | 3 | 0.118 | 1.196 | 1.196 | 0.118 | 6.159 |
| all types / medium | 1800 | human wait hours | 3 | 0.000 | 0.363 | 0.363 | 0.000 | 1.338 |
| all types / medium | 1800 | interruption hours | 3 | 0.000 | 4.238 | 4.238 | 0.000 | 5.594 |
| all types / medium | 1800 | downtime hours | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 24.899 |
| all types / medium | 1800 | overhead hours | 3 | 0.000 | 5.576 | 5.576 | 0.000 | 30.857 |
| all types / medium | 1800 | overhead share (overhead / active hours) | 3 | 0.000 | 0.999 | 0.999 | 0.000 | 5.106 |
| all types / complex | 300 | human wait hours | 4 | 0.000 | 0.402 | 0.618 | 0.000 | 1.330 |
| all types / complex | 300 | interruption hours | 4 | 0.000 | 8.462 | 12.204 | 0.000 | 14.941 |
| all types / complex | 300 | downtime hours | 4 | 0.000 | 0.000 | 0.259 | 0.000 | 0.502 |
| all types / complex | 300 | overhead hours | 4 | 0.402 | 8.462 | 13.324 | 0.402 | 16.530 |
| all types / complex | 300 | overhead share (overhead / active hours) | 4 | 0.279 | 0.927 | 3.401 | 0.279 | 36.181 |
| all types / complex | 900 | human wait hours | 4 | 0.000 | 0.011 | 0.103 | 0.000 | 0.208 |
| all types / complex | 900 | interruption hours | 4 | 0.000 | 8.296 | 11.871 | 0.000 | 14.608 |
| all types / complex | 900 | downtime hours | 4 | 0.000 | 0.000 | 0.092 | 0.000 | 0.335 |
| all types / complex | 900 | overhead hours | 4 | 0.208 | 8.296 | 12.309 | 0.208 | 14.711 |
| all types / complex | 900 | overhead share (overhead / active hours) | 4 | 0.127 | 0.791 | 2.184 | 0.127 | 20.710 |
| all types / complex | 1800 | human wait hours | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| all types / complex | 1800 | interruption hours | 4 | 0.000 | 8.046 | 11.371 | 0.000 | 14.108 |
| all types / complex | 1800 | downtime hours | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.085 |
| all types / complex | 1800 | overhead hours | 4 | 0.000 | 8.046 | 11.456 | 0.000 | 14.108 |
| all types / complex | 1800 | overhead share (overhead / active hours) | 4 | 0.000 | 0.698 | 1.922 | 0.000 | 12.367 |

No record with complete coverage (n 0): Bug / simple; Feature / simple; Task / simple; Task / medium; no type / simple; all types / simple

### issue type plus complex or not complex

| Class | Idle seconds | Figure | n | p25 | p50 | p75 | min | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / not-complex | 300 | human wait hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 300 | interruption hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 300 | downtime hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 300 | overhead hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / not-complex | 900 | human wait hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 900 | interruption hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 900 | downtime hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 900 | overhead hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / not-complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
| Bug / not-complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / complex | 300 | human wait hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | interruption hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | downtime hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | overhead hours | 1 | n only | - | - | - | - |
| Bug / complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / complex | 900 | human wait hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | interruption hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | downtime hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | overhead hours | 1 | n only | - | - | - | - |
| Bug / complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
| Bug / complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| Feature / complex | 300 | human wait hours | 3 | 0.618 | 1.024 | 1.024 | 0.618 | 1.330 |
| Feature / complex | 300 | interruption hours | 3 | 0.000 | 12.204 | 12.204 | 0.000 | 14.941 |
| Feature / complex | 300 | downtime hours | 3 | 0.000 | 0.259 | 0.259 | 0.000 | 0.502 |
| Feature / complex | 300 | overhead hours | 3 | 1.024 | 13.324 | 13.324 | 1.024 | 16.530 |
| Feature / complex | 300 | overhead share (overhead / active hours) | 3 | 0.294 | 0.927 | 0.927 | 0.294 | 3.401 |
| Feature / complex | 900 | human wait hours | 3 | 0.011 | 0.103 | 0.103 | 0.011 | 0.480 |
| Feature / complex | 900 | interruption hours | 3 | 0.000 | 11.871 | 11.871 | 0.000 | 14.608 |
| Feature / complex | 900 | downtime hours | 3 | 0.000 | 0.092 | 0.092 | 0.000 | 0.335 |
| Feature / complex | 900 | overhead hours | 3 | 0.480 | 12.309 | 12.309 | 0.480 | 14.711 |
| Feature / complex | 900 | overhead share (overhead / active hours) | 3 | 0.118 | 0.791 | 0.791 | 0.118 | 2.184 |
| Feature / complex | 1800 | human wait hours | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Feature / complex | 1800 | interruption hours | 3 | 0.000 | 11.371 | 11.371 | 0.000 | 14.108 |
| Feature / complex | 1800 | downtime hours | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.085 |
| Feature / complex | 1800 | overhead hours | 3 | 0.000 | 11.456 | 11.456 | 0.000 | 14.108 |
| Feature / complex | 1800 | overhead share (overhead / active hours) | 3 | 0.000 | 0.698 | 0.698 | 0.000 | 1.922 |
| no type / complex | 300 | human wait hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | interruption hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | downtime hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | overhead hours | 1 | n only | - | - | - | - |
| no type / complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / complex | 900 | human wait hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | interruption hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | downtime hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | overhead hours | 1 | n only | - | - | - | - |
| no type / complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
| no type / complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / no-paths | 300 | human wait hours | 1 | n only | - | - | - | - |
| no type / no-paths | 300 | interruption hours | 1 | n only | - | - | - | - |
| no type / no-paths | 300 | downtime hours | 1 | n only | - | - | - | - |
| no type / no-paths | 300 | overhead hours | 1 | n only | - | - | - | - |
| no type / no-paths | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / no-paths | 900 | human wait hours | 1 | n only | - | - | - | - |
| no type / no-paths | 900 | interruption hours | 1 | n only | - | - | - | - |
| no type / no-paths | 900 | downtime hours | 1 | n only | - | - | - | - |
| no type / no-paths | 900 | overhead hours | 1 | n only | - | - | - | - |
| no type / no-paths | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| no type / no-paths | 1800 | human wait hours | 1 | n only | - | - | - | - |
| no type / no-paths | 1800 | interruption hours | 1 | n only | - | - | - | - |
| no type / no-paths | 1800 | downtime hours | 1 | n only | - | - | - | - |
| no type / no-paths | 1800 | overhead hours | 1 | n only | - | - | - | - |
| no type / no-paths | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| all types / not-complex | 300 | human wait hours | 1 | n only | - | - | - | - |
| all types / not-complex | 300 | interruption hours | 1 | n only | - | - | - | - |
| all types / not-complex | 300 | downtime hours | 1 | n only | - | - | - | - |
| all types / not-complex | 300 | overhead hours | 1 | n only | - | - | - | - |
| all types / not-complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| all types / not-complex | 900 | human wait hours | 1 | n only | - | - | - | - |
| all types / not-complex | 900 | interruption hours | 1 | n only | - | - | - | - |
| all types / not-complex | 900 | downtime hours | 1 | n only | - | - | - | - |
| all types / not-complex | 900 | overhead hours | 1 | n only | - | - | - | - |
| all types / not-complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| all types / not-complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
| all types / not-complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
| all types / not-complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
| all types / not-complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
| all types / not-complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
| all types / complex | 300 | human wait hours | 5 | 0.618 | 1.024 | 1.330 | 0.402 | 2.055 |
| all types / complex | 300 | interruption hours | 5 | 0.000 | 4.655 | 12.204 | 0.000 | 14.941 |
| all types / complex | 300 | downtime hours | 5 | 0.000 | 0.000 | 0.259 | 0.000 | 0.502 |
| all types / complex | 300 | overhead hours | 5 | 1.024 | 6.710 | 13.324 | 0.402 | 16.530 |
| all types / complex | 300 | overhead share (overhead / active hours) | 5 | 0.294 | 0.927 | 1.547 | 0.279 | 3.401 |
| all types / complex | 900 | human wait hours | 5 | 0.103 | 0.208 | 0.480 | 0.011 | 1.588 |
| all types / complex | 900 | interruption hours | 5 | 0.000 | 4.488 | 11.871 | 0.000 | 14.608 |
| all types / complex | 900 | downtime hours | 5 | 0.000 | 0.000 | 0.092 | 0.000 | 0.335 |
| all types / complex | 900 | overhead hours | 5 | 0.480 | 6.076 | 12.309 | 0.208 | 14.711 |
| all types / complex | 900 | overhead share (overhead / active hours) | 5 | 0.127 | 0.791 | 1.196 | 0.118 | 2.184 |
| all types / complex | 1800 | human wait hours | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 1.338 |
| all types / complex | 1800 | interruption hours | 5 | 0.000 | 4.238 | 11.371 | 0.000 | 14.108 |
| all types / complex | 1800 | downtime hours | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.085 |
| all types / complex | 1800 | overhead hours | 5 | 0.000 | 5.576 | 11.456 | 0.000 | 14.108 |
| all types / complex | 1800 | overhead share (overhead / active hours) | 5 | 0.000 | 0.698 | 0.999 | 0.000 | 1.922 |

No record with complete coverage (n 0): Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex

### Illustration of the standard allowance (owner value A-5)

Rule stored in policy.json: median, over records with complete coverage, of overhead hours divided by active hours, per component, rounded to the nearest 5 percentage points, at the middle idle threshold; no illustration when fewer than 5 records qualify.

Computed, not chosen: at idle 900 s, over n 7 records with complete coverage, the median share of active hours is, rounded to the nearest 5 percentage points: human wait 10 percent, interruption 90 percent, downtime 0 percent, all overhead 120 percent. Each is its own median, so the parts need not add up to the total.
