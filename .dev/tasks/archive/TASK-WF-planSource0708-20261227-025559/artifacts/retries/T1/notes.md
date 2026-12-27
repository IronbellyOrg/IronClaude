99ee85fb92ebc5238f6bdfb9eebc70eef60ee99b
A1 r1-1 F1.3 minor .dev/eval-workspaces/exp-finding-followups/freeze.py:53 ac=scope n,n,n,n build_export does not check that issues_dir holds snapshot.json, so a half-written snapshot folder would be exported without error
A2 r2-1 F2.1 note .dev/eval-workspaces/exp-finding-followups/freeze.py:16 ac=scope n,n,n,n the constant HIDDEN is not used by the export; task 2 is to use it or it is removed
A2 r2-1 F2.2 minor .dev/eval-workspaces/exp-finding-followups/freeze.py:54 ac=scope n,n,n,n an existing but empty issues folder gives an export with no issues folder and no error
A2 r2-1 F2.3 minor .dev/eval-workspaces/exp-finding-followups/freeze.py:49 ac=scope n,n,n,n a link planted at the part folder path would be written through
