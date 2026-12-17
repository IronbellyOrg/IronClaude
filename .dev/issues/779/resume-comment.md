## Resume notes for the Orca idle-CPU investigation (written 2026-11-25)

Purpose: let someone who has not seen the investigation pick it up. It collects everything the coordinator session measured on 2026-11-24, what was ruled out, and what to do next. No addresses, hostnames or secrets are included on purpose. "The workspace" means the Coder workspace container that runs Orca. Anything not re-checked while writing this is marked UNVERIFIED.

State when the investigation stopped: the cause of the roughly 60 frames per second is still not found. Nothing was fixed or changed in Orca, the runtime or the display.

### Setup (as reported by the coordinator session)

- Orca (orca-ide 1.4.245) is an Electron app inside a Coder workspace container (Docker under Sysbox) on a QEMU virtual machine on Proxmox. No GPU device is present (seen from inside the container).
- It draws on a virtual display (Xvfb, 1280x1024x24). Chromium uses software GL (Mesa llvmpipe).
- The owner views Orca through a web client over a private tailnet (userspace tailscaled, `tailscale serve` proxying to the local loopback port 6768). The machine has 28 virtual CPUs and 76 GB of memory.
- Orca terminals live in a separate Orca daemon (a child of the Coder agent), not in the app process.

## Findings so far (each with how it was measured)

1. **The busy part is the GPU process of Orca's embedded Chromium, thread `VizCompositor`.** Measured with per-thread CPU listing (`ps -L` / `top -H` style) on the process. About 26 to 32 percent of one core in 5-second samples, later 40 to 59 percent in 6-second samples. Its lifetime average matches the current rate (87 CPU minutes in 5.6 hours), so the load does not follow what workers or terminals are doing. It ran at the same rate when no worker was running.
2. **Software rendering is confirmed.** `libLLVM` and `llvmpipe` threads are loaded in the GPU process, and the X display is Xvfb.
3. **Frames come at about 60 to 74 per second.** Measured with a 10-second `strace -c` summary and a 3-second `strace -tt -T` of the VizCompositor thread, run as root (see Runbook, because ptrace is limited to a thread's own children for a normal user). The thread sleeps 13 to 16 ms, wakes, sends a 112-byte message on one socket, repeats: 223 messages in 3 s. Kernel time was only 0.16 s per 10 s, so the CPU is spent drawing in user code between system calls.
4. **Each frame is a window-sized buffer.** About 38 times a second the thread maps a 5.2 to 5.3 MB block. 1280 x 1024 x 4 bytes is 5.24 MB. This size match is an inference, not a direct proof.
5. **The frame requests start in the Orca renderer.** Sampling all Orca threads for 6 s: the single renderer process's `Compositor` thread woke about 120 times a second, its main thread about 50 times a second and used about 5.6 percent of a core. A plain CSS animation would not wake the main thread, so a script loop (`requestAnimationFrame`) is suspected. This is an inference. No code name was captured.
6. **A restart does not clear it.** The owner killed the app and started it again: the new GPU process was 51 seconds old and already at 34 percent, with the drawing thread at 59 percent in a 6-second sample. So the load starts within the first seconds of a fresh Orca.
7. **Number of sessions: not shown to be the cause, not disproven.** Evidence: the load averaged 26 percent across hours with about 100 live worker terminals and was the same at a quiet time. The renderer's long script tasks did follow worker activity (968 ms per minute when about 100 workers started, 6 ms per minute later), so sessions load the renderer a little but not the GPU thread. The effect of the 30 or so open terminals was not tested by closing any.
8. **Other CPU users in the same container, at times as large as Orca's GPU process** (single `top` reads, not averaged): `codegraph serve --mcp` at 58 percent of a core (right after the restart; cause not looked at, possibly re-reading many files written under `.dev/`), a `gh api graphql` poll at 26 percent, the issue watcher at 13 percent.
9. **A later independent read (2026-11-24 backlog review) could not reproduce the load.** One 3-second sample with no browser client and fewer terminals showed Orca at 4.3 percent of a core. Conditions of that sample are UNVERIFIED. It may mean the load depends on the client or terminal count, or that it varies over time. This is the main reason to reproduce before changing anything.
10. **A leftover small window existed on the display** ("Orca keeps failing to load", 544x182) from a reload loop at about 11:42 UTC (6 reloads in 4 minutes). Orca's own text for it says the cause is usually the graphics driver. It was not the frame source (see ruled out).

## What was ruled out (CPU stayed the same after each)

- Hiding the main Orca window on the display (drawing thread 40 to 42 percent shown, 41 to 49 percent hidden). Method: unmapping the window with xdotool, measuring the thread, mapping it back.
- Hiding the "keeps failing to load" window (39 to 46 percent).
- Closing the owner's browser client (the web view). Owner measured unchanged CPU.
- Restarting the Orca app (load came straight back, see finding 6). Terminals and the daemon survived: all 31 terminals and the coordinator session were still alive afterwards.
- Other users' Orca processes: all Orca processes are owned by the workspace user inside the container's own process namespace (273 processes visible, all its own). Other workspaces run in separate containers and could only compete for the shared virtual CPUs.
- The leftover crash loop as cause (it was a theory; the restart disproved it).
- A GPU as the answer: little benefit. A GPU makes each frame cheaper but does not stop 60 frames a second, and Xvfb cannot use a GPU, so the display setup would also change. Passing a card through to the Coder VM is feasible. Sharing it across workspace containers is possible, but NVIDIA is not supported inside Sysbox containers (Sysbox issue 50 is open, per vendor docs). Intel and AMD via the render device (`/dev/dri`) still work under Sysbox, per the same docs. Not verified: whether the Coder Terraform setup can pass the device. The owner decided not to file a separate issue.

## Open questions

1. What asks for a frame every 16 ms? A page animation, a script loop, a canvas or WebGL surface, or a spinner (the UI has an infinite `loadingRotate` animation, only a candidate)? No code location was captured.
2. Does the load depend on a connected client, the terminal count, or time since start (finding 9 says it was low once)?
3. Does the cost scale with pixels (resolution test not run)? Does a Chromium flag or frame cap help?
4. Is the frame source on the headless display at all, or does Orca keep a page rendering for remote clients by design?
5. Who owns the fix? The code that starts Orca is the root-owned `/opt/aidev/orca/runtime.mjs` (and the Orca build itself), outside this repo. UNVERIFIED: who owns that image.
6. Why was `codegraph serve --mcp` at 58 percent, and is it a larger CPU problem than Orca's? Not investigated.
7. The only page-side test (a `requestAnimationFrame` counter in a browser console) showed 2 calls in 5 s, but that page could not connect to Orca (WebSocket failures, 504 responses on assets after the restart), so it says nothing about a connected page.

## Runbook (to measure and reproduce)

All read-only unless stated. Do not restart Orca by hand (see the caution at the end).

1. Find the processes. `ps -eo pid,ppid,etimes,pcpu,args --sort=-pcpu | head -20`. The main process has no `--type=`; the GPU process has `--type=gpu-process`; the renderer has `--type=renderer`.
2. Sample per-thread CPU for 60 s, with a connected browser client and 30 or more terminals (the load condition of the report): `top -H -b -d 5 -n 12 -p <gpu pid>,<main pid>,<renderer pid>`. Confirm the busy thread is `VizCompositor`. Record the average. Repeat with no client and few terminals, since one sample showed only 4.3 percent.
3. System-call rhythm of the busy thread, as root (a normal user is blocked because ptrace is limited to a process's own children, and do not lower that setting):
   - `ps -L -o tid,comm,pcpu -p <gpu pid> --sort=-pcpu | head -3`
   - `sudo timeout 10 strace -c -p <viz tid> -o /tmp/viz-summary.txt; cat /tmp/viz-summary.txt`
   - `sudo timeout 3 strace -tt -T -p <viz tid> -o /tmp/viz-trace.txt; head -60 /tmp/viz-trace.txt`
   A repeating 13 to 16 ms rhythm of a small send on one socket means a frame per tick.
4. Renderer wakeups: sample the renderer's threads (`Compositor`, main) for 6 s with `top -H -b -d 6 -n 2 -p <renderer pid>`.
5. Frame source in a connected page (needs a page that really connects to Orca, for example through the tailnet route, not a broken route). In the browser console paste this (it restores itself after 5 s):
   `let c={};const o=window.requestAnimationFrame;window.requestAnimationFrame=function(f){const s=(new Error().stack||'').split('\n').slice(2,5).join(' | ');c[s]=(c[s]||0)+1;return o.call(this,f)};setTimeout(()=>{window.requestAnimationFrame=o;console.table(Object.entries(c).sort((a,b)=>b[1]-a[1]).slice(0,5))},5000)`
   Then list animations that never stop:
   `document.getAnimations().filter(a=>a.effect?.getTiming().iterations===Infinity).map(a=>[a.animationName||a.constructor.name, a.effect.target?.tagName, String(a.effect.target?.className).slice(0,60)])`
   Fuller version: DevTools Performance tab, record 4 s idle, look for "Animation Frame Fired" every 16 ms and read its call stack. Optionally turn on Rendering, Paint flashing and Frame Rendering Stats. Note this inspects the browser's own copy of the page, which is not proven to be the same loop as the one on the server's display.
6. Window list on the display, for checking leftovers: `DISPLAY=:99 xdotool search --name "keeps failing to load"`. Hiding is reversible with `xdotool windowunmap <id>` and `xdotool windowmap <id>`. Never use `windowclose`.
7. Resolution test (changes the display, needs the owner and the template owner): start the display at 800x600 or 640x480 instead of 1280x1024 and compare CPU. A fall in proportion to pixels says each frame is too costly; no change says too many frames. The display size is set where the workspace starts Xvfb (the Coder template, outside this repo).
8. Flag test (needs a managed restart, see caution): start Orca with one Chromium flag at a time and compare: `--disable-gpu`, `--disable-gpu-compositing`, `--disable-software-rasterizer`, `--in-process-gpu`; first check whether Orca already passes any.
9. Tracing: Chromium `chrome://tracing` or `--trace-startup` with `viz` and `cc` categories, or `--enable-logging=stderr --vmodule=*/viz/*=1`.
10. Rule non-Orca users in or out: `top -b -n1 -o %CPU | head -20`; then stop `codegraph serve --mcp`, the `gh api graphql` poll and the issue watcher one at a time and note how much the total drops.
11. Compare with the same build on a host with a real GPU, or `xvfb-run` at a low frame rate.

**Caution on restarts.** Killing the app and running `orca open` by hand bypasses the managed runtime (`/opt/aidev/orca/runtime.sh`). After that the runtime no longer owns an Orca, `runtime.sh offer` fails, and the Pair Orca pane only shows "Waiting for Orca to finish starting...". The coordinator did exactly this on 2026-11-24 and it also left Orca stopped for a time and moved the second random listener port, which broke the Coder web route (504s). A debug restart must go through `runtime.sh stop` then `runtime.sh start "<the workspace's own Orca app address>"`, then confirm `runtime.sh offer` works. The app address is not readable from inside the container; the owner supplies it from the Coder workspace page (see the owner decisions below on whether that is currently allowed). Terminals survive an app restart because the daemon is separate; a clean quit was not tested.

## Next options, in order

1. Reproduce first, read-only: steps 1 and 2 under the load condition of the report, and again with no client and few terminals. If the load does not reproduce, stop and record that.
2. Capture the frame source in a connected page (steps 5 and 4). This names the code, and decides whether it is a report for the Orca maintainers.
3. Isolate non-Orca CPU (step 10), especially `codegraph serve --mcp`, which may be a bigger win for less effort.
4. Resolution test (step 7). It needs the display setting changed in the template and an Orca restart.
5. Flag test and frame cap (step 8) through the managed runtime, then change the start invocation in `/opt/aidev/orca/runtime.mjs` only after the earlier steps show which flag works.
6. Hand the finding to the owner of the Orca build and the image if the loop is in Orca's own interface code. A GPU is not recommended for Orca's rendering.

## Owner decisions already given

- Do not file a separate issue for a GPU for the Coder VM (answer "No").
- Do not put workspace addresses, URLs or IP addresses in the issue.
- The owner chose the developer-tools recording over the resolution test and the codegraph check at the time, and closed the web client and restarted Orca once as tests; both left the CPU unchanged.
- Network route: everything is routed through the private tailnet, not the Coder app address.
- 2026-11-25: the owner cancelled the Pair Orca and Orca restart effort ("Cancel pairing orca efforts"). Per the coordinator's saved note, do not run `runtime.sh start` or `stop` and do not restart Orca by hand unless the owner reopens it. So any restart-based step above (7, 8) needs a fresh go from the owner first.
- The issue's Complexity was set to Complex (from Simple) after the review could not reproduce the load. Priority P2, Size M. Ownership of the change (this repo or the team that maintains the image and the Orca build) is still undecided.
