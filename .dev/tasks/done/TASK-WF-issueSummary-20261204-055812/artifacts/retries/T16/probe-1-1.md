87218d78d49cd9d839db44796455d02207305532
## family per-agent-bullet-layout (review r1-1)
defect form: one bullet that covers several agents where the task asks for one bullet per agent
command: sed -n 7,16p CHANGELOG.md (the bullets of the new section; each must start with exactly one agent name)
before: three bullets (three personas together, three rf agents together, one shared installer bullet)
after: six bullets, one per agent, each starting with its own agent name (see the T16 log, section "one bullet per agent")
other sites of this family: none; the plan has no other "one bullet per" instruction
