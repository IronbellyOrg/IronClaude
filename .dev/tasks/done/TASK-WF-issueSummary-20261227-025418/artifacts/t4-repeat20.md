argv: bash -c 'set -o pipefail; for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do echo "run $i"; uv run pytest "tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only" -p no:cacheprovider -q 2>&1 | tail -n 1 || exit 1; done; echo "all 20 runs passed"'
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=20 of=41 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-025418/t4-repeat20-20261227T041958Z-1581e3e9.log sha256=1581e3e958c9fb6f829bf59a42c440a36856229af320e32ff4b27845c6aa271a bytes=730 lines=41 redactions=0
@@ raw 2-2 sha256=bea012e6376c05d89099c6b254a7f0aa5d7692390624596c907008d563ba9c91
3 passed, 1 warning in 3.33s
@@ raw 4-4 sha256=bcfd8d0fcbb0a32a614de93a86ee2e9600cad4753cd06c5d8c043475110d8b4c
3 passed, 1 warning in 2.27s
@@ raw 6-6 sha256=525bda45dafa428322c69ba2114b657c008ce35952c718d9cbe0a486ca52f37e
3 passed, 1 warning in 4.32s
@@ raw 8-8 sha256=f2a3f85c86bd896764fc60b2b057f22fc81a60cacc139b05fa33c03702d40950
3 passed, 1 warning in 4.59s
@@ raw 10-10 sha256=698ce67d0f6cd0f1062150659f47dc6940b7684f55cdef324cd3cec71024fea1
3 passed, 1 warning in 3.39s
@@ raw 12-12 sha256=92cb957d6d496e8f159dee520420ac1d3f057c74db2837222574b789dcbdd09a
3 passed, 1 warning in 2.36s
@@ raw 14-14 sha256=d408289f397f65822ce16659bec35590947806357bb066121e2343a291982434
3 passed, 1 warning in 2.29s
@@ raw 16-16 sha256=5c9e2559ea26fc8fab66bc87ae08d01f044167155c0bb2944551a0ec41e80dee
3 passed, 1 warning in 2.34s
@@ raw 18-18 sha256=e394c61c7a75e9caeb263a00653ae8fd008534086311a10638e3973bd538b07b
3 passed, 1 warning in 2.43s
@@ raw 20-20 sha256=7daf122e130e79b30785dbb78840828712be85451c45441e9c6e5289112d4fcf
3 passed, 1 warning in 2.52s
@@ raw 22-22 sha256=24d10091fee7a359677699d94340722c49554258c1831ddd93a69736743ebf69
3 passed, 1 warning in 3.46s
@@ raw 24-24 sha256=75648eddb6c0bf2c756a5629848f42994661166ddf9c9b703f29f9f88d3ac015
3 passed, 1 warning in 2.53s
@@ raw 26-26 sha256=6b7ee38b363bf6cc3b3c191aed24ad22d80d8288924907fdad3650cd312c2b47
3 passed, 1 warning in 2.42s
@@ raw 28-28 sha256=750a4777ecfaa0eb1193130e77144735338eae9c348528d7e10b6179f2304fc9
3 passed, 1 warning in 2.35s
@@ raw 30-30 sha256=455a50c4339105371a7713bd54d6e3f0f2f3c7c1906ea72c7d3fcf8af7795719
3 passed, 1 warning in 3.45s
@@ raw 32-32 sha256=92cb957d6d496e8f159dee520420ac1d3f057c74db2837222574b789dcbdd09a
3 passed, 1 warning in 2.36s
@@ raw 34-34 sha256=7b928f5265db4a1afd2bec4df86f0701e595b215b0f82acb8ad2cac9a4c4a0fd
3 passed, 1 warning in 2.44s
@@ raw 36-36 sha256=27d2782b2080140fd158497b52e99e1b616e9cc5f26f20051111c6208a90b580
3 passed, 1 warning in 2.46s
@@ raw 38-38 sha256=194d6d388a006d8adae9208ccd87463d57c37cd5e2b749b3b505699b8166bef3
3 passed, 1 warning in 2.41s
@@ raw 40-40 sha256=8145e0988e7100a35c5e6386fff4643cdf790859101783916490592d8afebd5c
3 passed, 1 warning in 2.77s
