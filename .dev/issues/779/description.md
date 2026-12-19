# Description given to /sc:issue --create

Troubleshoot Orca-ide cpu performance optimizations

Put all of our findings and suggested debug steps into a new issue. Do not place the ip addresses or urls for my workspace here in the issue.

## Findings to carry into the issue (collected in the coordinator session on 2026-11-24; no workspace address, hostname or URL may appear in the issue)

Setup
- Orca (orca-ide 1.4.245, the aidev02 build) runs as an Electron app inside a Coder workspace container (Docker under Sysbox) on a QEMU VM that runs on Proxmox. It draws on a virtual display (Xvfb, 1280x1024x24). There is no GPU, so Chromium uses software GL (llvmpipe). The owner views Orca through a web client over a private tailnet (userspace tailscaled, `tailscale serve` proxying to 127.0.0.1:6768).
- Orca terminals live in a separate daemon process (a child of the Coder agent), so killing or restarting the Orca app does not kill terminals. Checked: 31 terminals and a Claude session survived an app restart.

Symptom
- The orca-ide main process sat at about 32% of a core, with the GPU process (its VizCompositor thread) at 30-60% of a core, while nothing visible was happening.

Measured
- The GPU process draws about 60 frames per second in software, roughly 5.2 MB per frame (window-sized buffers). Confirmed software rendering: libLLVM / llvmpipe loaded, X display is Xvfb.
- Cause of the frame loop (what requests a frame every ~16 ms) was NOT found.

Ruled out (CPU stayed the same after each)
- Hiding the main Orca window.
- Hiding the "Orca keeps failing to load" window.
- Closing the owner's browser client.
- Restarting Orca (the load came straight back).
- Other users' sessions: every process is owned by the workspace user inside the container's own pid namespace.
- The number of open sessions is not shown to be the cause (not proven either way; 31 terminals were open).

Inconclusive
- A web-page console session showed only 2 requestAnimationFrame calls per 5 s, but that page could not connect to Orca at the time, so it says nothing about a connected page.

Other CPU users seen in the same container (bigger than Orca at times)
- `codegraph serve --mcp` about 58% of a core.
- A `gh api graphql` poll about 26%.
- The issue watcher.

GPU evaluation (owner decided not to file a separate issue)
- Little benefit for Orca. Passing a GPU through to the Coder VM is feasible, but NVIDIA drivers are unsupported inside Sysbox containers, and all workspaces would have to share it.

Caution found while restarting
- Restarting Orca by hand (kill the process, then `orca open`) bypasses the managed runtime (`/opt/aidev/orca/runtime.sh`). The runtime then no longer owns an Orca, `runtime.sh offer` fails, and the "Pair Orca" pane only shows "Waiting for Orca to finish starting...". A restart for debugging must go through `runtime.sh stop` and `runtime.sh start "<app address>"`, as the workspace startup script does. (The address is the workspace's own Orca app address; keep it out of the issue.)

Suggested debug steps (none run yet, all UNVERIFIED as fixes)
1. Record a DevTools Performance trace on a connected Orca renderer page for 10 s while idle; look for a requestAnimationFrame loop, a CSS animation or transition (for example a spinner or pulsing indicator), or a canvas/WebGL surface that never stops redrawing.
2. Start Orca with Chromium flags one at a time and compare CPU: `--disable-gpu`, `--disable-gpu-compositing`, `--disable-software-rasterizer`, `--in-process-gpu`; check whether Orca already passes any of these.
3. Shrink the virtual display (for example 640x480) and see whether CPU falls in proportion to pixels; this separates "too many frames" from "each frame too costly".
4. Capture where the GPU process spends time: `perf top -p <gpu pid>` or `strace -f -c -p <gpu pid>` for 10 s, and `top -H -p <gpu pid>` to confirm the VizCompositor thread.
5. Trace which Orca window or view asks for frames: Chromium `chrome://tracing` / `--trace-startup` with the `viz` and `cc` categories, or `--enable-logging=stderr --vmodule=*/viz/*=1`.
6. Bisect by Orca state: no terminals, one terminal, 31 terminals; browser client attached or not; each Orca window shown or hidden. Record CPU of main and GPU process for each.
7. Rule the non-Orca users in or out with `top -b -n1 -o %CPU | head -20`: stop `codegraph serve --mcp`, the `gh api graphql` poll and the issue watcher in turn and note how much the total drops.
8. Compare with the same Orca build on a host with a real GPU or with `xvfb-run` at a low frame rate to confirm the cost is software compositing.

Goal / acceptance (proposed)
- Find what asks for ~60 frames per second on an idle Orca, and either remove it or cap it so the main plus GPU processes use well under 10% of one core when idle, without losing terminals or breaking the managed runtime.
