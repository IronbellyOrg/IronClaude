# Behaviour definitions

| # | Primitive | Asserted behaviour | Defining artifact | Fetch query | Status |
|---|---|---|---|---|---|
| 1 | Chromium/Electron child-process OOM score (zygote host) | raises oom_score_adj on child processes so the kernel OOM killer picks them before the browser process | chromium content/browser/zygote_host/zygote_host_impl_linux.cc `ZygoteHostImpl::AdjustRendererOOMScore` | the code that implements adjusting oom_score_adj of child processes | fetched:tavily (github.com/chromium/chromium .../zygote_host_impl_linux.cc; bugzilla.redhat.com/show_bug.cgi?id=581256: "We are adjusting oom_adj to make the renderer processes more likely to be killed") |

Note: row 1 defines the mechanism (raised OOM priority). That a specific kill on 2026-12-09 was done by the kernel OOM killer is still unobserved; see diagnosability-tasklist.md D1.
