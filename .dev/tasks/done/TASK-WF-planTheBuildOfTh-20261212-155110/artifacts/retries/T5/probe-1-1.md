c1b303e59a5b0c60806439f7d0c277cb8891e5fa
family: blank-line-after-bullets
defect form: a deletion that removes a block also removes the blank line that separated the surrounding blocks
command: grep -n -E -e '^(- \*\*C|Each workstream)' -- src/superclaude/skills/sc-post-release-protocol/SKILL.md
before:
47:- **C — Install & deploy scripts**: the path a brand-new user follows to get the vers
48:Each workstream **scans** the real code and release, **updates** what exists, **detects
226:- **Creation** — once `<output-dir>` is resolved in Wave 0, open `<output-dir>/audit
230:- **Chat-side mirroring** — the chat-side RUN/RESULT messages mirror the first and l
346:- **Confirm outward-facing / hard-to-reverse actions** — provisioning a VM, running 
coupled sites: the other deletion site of this task is the D and E paragraphs before the heading "### Workstream C e2e" (lines 186 to 188 hold the C paragraph, a blank line, the heading)
after:
47:- **C — Install & deploy scripts**: the path a brand-new user follows to get the vers
49:Each workstream **scans** the real code and release, **updates** what exists, **detects
227:- **Creation** — once `<output-dir>` is resolved in Wave 0, open `<output-dir>/audit
231:- **Chat-side mirroring** — the chat-side RUN/RESULT messages mirror the first and l
347:- **Confirm outward-facing / hard-to-reverse actions** — provisioning a VM, running 
