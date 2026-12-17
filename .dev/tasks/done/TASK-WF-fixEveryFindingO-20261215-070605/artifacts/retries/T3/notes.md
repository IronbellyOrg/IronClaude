13ca8fbe2d7972a65a1cd444b9c0dbc3ce3e9381
A1 r1-1 F1.1 minor src/superclaude/skills/sc-release-protocol/scripts/release.sh:740 ac=T3.AC2 chk=n,n,n,n a failed fetch or cat-file of the remote tag object stops tag_message_unreadable even when staging is unmoved and the record parent is available (the plan allows the record fallback); left as is, minors are recorded only
A1 r1-1 F1.2 note src/superclaude/skills/sc-release-protocol/scripts/release.sh:701 ac=T3.AC1 chk=n,n,n,n the tag object is always fetched, not only when it is not local; it writes only FETCH_HEAD
A1 r1-1 F1.3 note src/superclaude/skills/sc-release-protocol/scripts/release.sh:768 ac=scope chk=n,n,n,n the MP_COMMIT-empty and ST_WORD-is-MERGED guards are always true or false now that TAGGED is split out; harmless
