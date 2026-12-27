3b1cc87a48fe994291fb5bdcbb460f4ba32e934d e4e17abe303f30733f21d52fdc54286dc09e8528
T2.AC1 unmet docs/user-guide/mcp-installation.md:89 (F1.1, F1.2)
T2.AC2 met ./artifacts/t2-checks.md:3-5
F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=docs/user-guide/mcp-installation.md:89 anchor=calls the gateway recommended or the default chk=y,n,n,n family=gateway-called-default fix=Rewrite the sentence so it says the menu has no default and that choosing g only reports that the setup is off. first=A1 origin=inherited: the document still calls g the default of the install menu.
F1.2 sev=blocking trigger=B2 ac=T2.AC1 at=docs/user-guide/mcp-installation.md:89 anchor=src/superclaude/cli/install_mcp.py:1310 chk=n,y,n,n family=gateway-called-default fix=Same edit as F1.1. covers="name it recommended or the default" first=A1 origin=inherited: the stated default g is false.
F1.3 sev=note trigger=none ac=T2.AC1 at=docs/reference/mcp-server-guide.md:22 anchor=none chk=n,n,n,n family=generic-install-sentence fix=Optionally except the gateway. first=start origin=inherited: a general install sentence sits beside a list that includes the gateway.
