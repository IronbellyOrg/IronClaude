209fa6fb7b6f32424ff9f645f8216d2432d0abfd
family=read-line-layout
defect: a key that enters only the plan hash is listed on a "hashed only" bullet, not on the "read" bullet of its file's block.
command: grep -n -F -e 'hashed only' src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
before:
52:Each file has one block of three bullets. "read by name" lists the keys a reader looks up by name. "hashed 
57:- hashed only: none
63:- hashed only: none
69:- hashed only: none
75:- hashed only: none
81:- hashed only: none
89:- hashed only: none
97:- hashed only: `iteration`
105:- hashed only: none
113:- hashed only: `whole file`
121:- hashed only: `whole file`
127:- hashed only: `whole file`
133:- hashed only: `whole file`
139:- hashed only: `text between BUILT-START and BUILT-END`
coupled sites: the preamble sentence of the section that describes the three bullets (line 52); the test of Task 7, which reads this layout (written later).
family=handoff-features-hashed
defect: a block says a file is not hashed or leaves it out, although the code hashes every file under handoff/.
command: grep -n -F -e 'handoff/' src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
before:
102:### `handoff/features/*.md`
108:These files are hashed as part of `handoff/*`: the text between `BUILT-START` and `BUILT-END` of each ente
136:### `handoff/*`
coupled sites: the paragraph under the handoff/features/*.md block; the handoff/* block.
after (family read-line-layout):
after (family handoff-features-hashed):
95:### `handoff/features/*.md`
100:These files are hashed as part of `handoff/*`: the text between `BUILT-START` and `BUILT-END` of each ente
124:### `handoff/*`
