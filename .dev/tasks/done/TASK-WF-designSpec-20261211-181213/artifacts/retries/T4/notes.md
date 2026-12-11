e5735b010aca115c12a1c431fa11000904139954
A1 r1-1 F1.1 minor tests/lifecycle/conftest.py:212 ac=scope n,n,n,n the lock sidecars of the two ledgers are not named in check_receipts; they lie in the ledger folder under root by construction.
A1 r1-1 F1.2 minor tests/lifecycle/test_launch_paths.py:36 ac=T4.AC1 n,n,n,n the row fixture is built before the sentinel variables are set in the pytest process; the path-variable loop still catches a copied variable.
A1 r1-1 F1.3 note tests/lifecycle/test_launch_paths.py:29 ac=T4.AC2 n,n,n,n _find_root is called with a path inside the checkout, not from the child working directory.
