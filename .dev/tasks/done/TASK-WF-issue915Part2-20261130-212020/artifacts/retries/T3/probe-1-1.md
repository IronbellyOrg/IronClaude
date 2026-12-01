eb7d022f236fe2aa04072a4fc1c6afb8a2234661
Family ac4-table: defect form = a corrections row without quoted old wording, quoted new wording or a named evidence file.
 command: grep -n -E "^\| " docs/reference/model-aliases.md
 before: the table at docs/reference/model-aliases.md:86-94 has two columns (Claim, Result) and seven rows
 coupled sites: the sentence "Pull request #935 documented the route ..." above the table; the AC1 check that the string "no invalid-schema call was sent" must not occur anywhere in the page.
after: ac4-table
58:| [D12: per-call exceptions](https://github.com/IronbellyOrg/IronCl
88:| Old wording (pull request #935) | New wording or result | Evidenc
90:| "A named or tier ID is excluded by that schema" (the rest of that
91:| Route step 2: "Once the type is discoverable, call `Agent(subagen
92:| "The route is documented, not proved to deliver a named backend."
93:| "optionally ending in `[1m]`" (agent frontmatter) | Confirmed for
94:| "The issue #915 probe could not observe excluded-tier acceptance;
95:| "Maintained named IDs come from the gateway-tier rows of packaged
96:| "A **named ID is not a pin**" and "Production accepts silent fail
