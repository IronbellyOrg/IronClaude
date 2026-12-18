cadde3ea6b8459e4f3f49750a80dfe9805947843
A1 r1-1 F1.1 note src/superclaude/cli/asks/commands.py:213 ac=scope n,n,n,n only the last path component of an edit target is tested with is_symlink, so an edit through a symlinked parent folder is checked rather than returned unavailable; the command only reads
A1 r1-1 F1.2 note src/superclaude/cli/asks/commands.py:273 ac=scope n,n,n,n the command has no timer of its own and relies on the hook's own timeout (design section 3.5); no AC test requires one
A1 r1-1 F1.3 note src/superclaude/cli/asks/commands.py:273 ac=scope n,n,n,n the stdin cap counts characters, not bytes, so multibyte text can pass the cap; design section 3.4 sets the 1 MiB cap only for the target file, which is checked in bytes
