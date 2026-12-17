## Bug Summary

orca-ide (the Orca Electron app) burns continuous CPU while idle: the main process holds about 32% of a core and its GPU process (VizCompositor thread) 30-60% of a core, driven by ~60 software-composited frames per second on a virtual display, even though nothing visible is happening.

## Environment (OS, version)

- OS: Linux (Electron app inside a Coder workspace container: Docker under Sysbox on a QEMU VM on Proxmox; virtual display Xvfb 1280x1024x24, no GPU, Chromium software GL via llvmpipe; viewed through a web client over a private tailnet with a userspace tailscaled `tailscale serve` proxy)
- Version: orca-ide 1.4.245

## Current Behavior

- The orca-ide main process sits at about 32% of a core with the GPU process (its VizCompositor thread) at 30-60% of a core while idle.
- The GPU process draws about 60 frames per second in software, roughly 5.2 MB per frame (window-sized buffers). Software rendering confirmed: libLLVM / llvmpipe loaded, X display is Xvfb.
- The cause of the frame loop (what requests a frame every ~16 ms) was NOT found.
- Ruled out (CPU stayed the same after each): hiding the main Orca window; hiding the "Orca keeps failing to load" window; closing the browser client; restarting Orca (the load came straight back).
- Ruled out: other users' sessions — every process is owned by the workspace user inside the container's own pid namespace.
- Not shown to be the cause either way: the number of open sessions (31 terminals were open).
- Inconclusive: a web-page console session showed only 2 requestAnimationFrame calls per 5 s, but that page could not connect to Orca at the time, so it says nothing about a connected page.
- Other CPU users seen in the same container, at times bigger than Orca: `codegraph serve --mcp` about 58% of a core; a `gh api graphql` poll about 26%; the issue watcher.
- GPU evaluation (no separate issue): passing a GPU through to the Coder VM is feasible, but NVIDIA drivers are unsupported inside Sysbox containers, all workspaces would share it, and there is little benefit for Orca.
- Orca terminals live in a separate daemon process (a child of the Coder agent), so killing or restarting the Orca app does not kill terminals; 31 terminals and a Claude session survived an app restart.
- Caution when restarting for debugging: killing the process and running `orca open` by hand bypasses the managed runtime (`/opt/aidev/orca/runtime.sh`); the runtime then no longer owns an Orca, `runtime.sh offer` fails, and the "Pair Orca" pane only shows "Waiting for Orca to finish starting...". A debug restart must go through `runtime.sh stop` and `runtime.sh start "<app address>"` (the workspace's own Orca app address), as the workspace startup script does.

## Expected Behavior

Find what asks for ~60 frames per second on an idle Orca and either remove it or cap it, so the main plus GPU processes use well under 10% of one core when idle, without losing terminals or breaking the managed runtime.

## Steps to Reproduce

1. Start Orca via the managed runtime in the Coder workspace container (Xvfb virtual display, no GPU) with terminals and a browser client attached, then leave it idle.
2. Observe the main and GPU process CPU (for example `top -H`): main about 32% of a core, GPU process VizCompositor thread 30-60%, ~60 fps of software compositing while nothing visible changes.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium — degraded behaviour (wasted CPU) with a workaround (the machine still works; other container processes are starved of CPU at times), not data loss or outage.
- Blast Radius: this workspace container's CPU budget; competing processes (codegraph, gh poll, issue watcher) contend with the idle frame loop.

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

Not applicable — orca-ide is an external Electron app, not part of this repo's code. The managed runtime script `/opt/aidev/orca/runtime.sh` and its `stop` / `start "<app address>"` / `offer` subcommands are the relevant integration point in the workspace. No codebase pass was run (quick depth).

## Related Issues

None found.

## Priority

Medium: degraded behaviour with a workaround — idle CPU waste that still leaves the workspace usable, per the priority rule set in refs/create.md.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master.

Commands, in order: /sc:troubleshoot, then /sc:workflow, /sc:implement, /sc:pr-submit --monitor 3.

Steps, in order (debug steps first, all currently UNVERIFIED as fixes; any restart of Orca must go through `runtime.sh stop` and `runtime.sh start "<app address>"`, never a manual kill plus `orca open`):

- Step 1: Record a DevTools Performance trace on a connected Orca renderer page for 10 s while idle; look for a requestAnimationFrame loop, a CSS animation or transition (for example a spinner or pulsing indicator), or a canvas/WebGL surface that never stops redrawing.
- Step 2: Start Orca with Chromium flags one at a time and compare CPU: `--disable-gpu`, `--disable-gpu-compositing`, `--disable-software-rasterizer`, `--in-process-gpu`; check whether Orca already passes any of these.
- Step 3: Shrink the virtual display (for example 640x480) and see whether CPU falls in proportion to pixels; this separates "too many frames" from "each frame too costly".
- Step 4: Capture where the GPU process spends time: `perf top -p <gpu pid>` or `strace -f -c -p <gpu pid>` for 10 s, and `top -H -p <gpu pid>` to confirm the VizCompositor thread.
- Step 5: Trace which Orca window or view asks for frames: Chromium `chrome://tracing` / `--trace-startup` with the `viz` and `cc` categories, or `--enable-logging=stderr --vmodule=*/viz/*=1`.
- Step 6: Bisect by Orca state: no terminals, one terminal, 31 terminals; browser client attached or not; each Orca window shown or hidden. Record CPU of main and GPU process for each.
- Step 7: Rule the non-Orca users in or out with `top -b -n1 -o %CPU | head -20`: stop `codegraph serve --mcp`, the `gh api graphql` poll and the issue watcher in turn and note how much the total drops.
- Step 8: Compare with the same Orca build on a host with a real GPU or with `xvfb-run` at a low frame rate to confirm the cost is software compositing.
- Step 9: Apply the fix the debug steps point to (remove or cap the frame source, or add the effective Chromium flag / frame-rate cap to the managed runtime's Orca start invocation in `runtime.sh`), keeping terminals intact and the managed runtime ownership working.

## Test plan

- Tests to add or change: no automated test fits (external Electron app); manual check.
- Regression gate: existing repo suite and lint stay green for any runtime/startup-script change; `runtime.sh offer` must succeed after any restart.
- How a reviewer verifies: with Orca idle for 60 s, measure the main process and the GPU process CPU before and after the change (for example `top -H -p <pid>` averaged over 60 s); pass = main plus GPU well under 10% of one core idle, all terminals still alive, and `runtime.sh offer` still works after a `runtime.sh stop` / `runtime.sh start` cycle.

<!-- sc:issue:create template=issue-bug-simple -->
