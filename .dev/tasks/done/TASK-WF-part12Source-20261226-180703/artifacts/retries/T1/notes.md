fee0b4f3f155ab2823ac8fcf32e3583dae5374aa
A3 r3-1 F3.1 minor src/superclaude/cli/install_mcp.py:743 ac=scope n,n,n,n first=A3 origin=new An older IPv6 address that is not the installer's own, such as http://[fd00::1]:4000/mcp, is printed as http://fd00::1:4000, so the port cannot be told apart from the address. This affects only how the line reads and exposes nothing extra.
superseded A2 r2-1 F2.2 minor src/superclaude/cli/install_mcp.py:764 ac=scope n,n,n,n No test tells the corrected package-name list from the old one, so putting the old list back would still pass every test.
