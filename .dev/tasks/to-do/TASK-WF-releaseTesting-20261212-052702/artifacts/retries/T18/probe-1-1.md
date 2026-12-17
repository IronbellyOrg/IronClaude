3b733acb3a675302c2e371d2a9ca3bac45cf10d9
family: a4-vacuous-pass
command: grep -n -E 'FAKE_GH|FAKE_AK|GH_TOKEN|ANTHROPIC_API_KEY' docs/testing/release/XC-cross-cutting.md docs/testing/release/README.md
before:
XC-cross-cutting.md:206 XC-cross-cutting.md:213 XC-cross-cutting.md:214 XC-cross-cutting.md:215 XC-cross-cutting.md:216 XC-cross-cutting.md:219 XC-cross-cutting.md:227 
family: src-path-in-step-file
command: grep -n 'src/superclaude' docs/testing/release/README.md docs/testing/release/XC-cross-cutting.md
before:
README.md:5 XC-cross-cutting.md:3 XC-cross-cutting.md:141 XC-cross-cutting.md:300 
coupled sites: README placeholder table and e2e-install.sh contract, the A1 to A3 entries that mention the fake values, the T19 interface note
after: a4-vacuous-pass: XC-cross-cutting.md:206 XC-cross-cutting.md:213 XC-cross-cutting.md:214 XC-cross-cutting.md:215 XC-cross-cutting.md:216 XC-cross-cutting.md:217 XC-cross-cutting.md:218 XC-cross-cutting.md:220 XC-cross-cutting.md:228 README.md:98 README.md:118 README.md:123 README.md:125 (line 217 is now the call that passes both values; 218 the injected= proof)
after: src-path-in-step-file: none (only plugins/superclaude/ at XC-cross-cutting.md 301 and 309 matches a broader superclaude/ grep: the plugin copy tree)
