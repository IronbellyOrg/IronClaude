# Making IronbellyOrg/IronClaude private: facts and steps (2026-11-26)

Facts read today (gh and GitHub Docs):
- The repo is PUBLIC and is a FORK of SuperClaude-Org/SuperClaude_Framework. It has 1 star, 0 watchers, 295 MB, and 1 public child fork (ironbelly/IronClaudeV5).
- The organization IronbellyOrg is on the Free plan with 12 seats. Free plan private repos have no branch protection and no rulesets (found while planning issue 702).
- GitHub Docs, "Setting repository visibility": going public to private erases stars and watchers, leaves current forks public and detached, unpublishes Pages, and turns off code scanning unless Code Security is on.
- GitHub Docs, "Detaching a fork": the self-service "Leave fork network" works only if the fork is public, under 1 GB and has no child forks. The new repository then keeps NO issues, pull requests, wikis, stars, watchers or comments. Support-assisted detachment can keep issues and pull request history.

Not verified: whether the settings page blocks "Change visibility" for a fork of a public repository (the usual rule is that it does, so detach first); GitHub Team price and Actions minute limits (from memory, check).

Steps
1. Decide the plan and home. Free plan loses the rulesets just applied. Options: upgrade IronbellyOrg to Team, or transfer the repo to IronbellyGroup (Team plan, private repos supported). Transfer keeps issues, but the org-level Complexity and Priority fields and project links belong to IronbellyOrg and would need re-creating.
2. Back up: `git clone --mirror`, plus a JSON export of issues, comments, PRs and discussions with `gh`.
3. Detach from the fork network. Only GitHub Support keeps issues and pull requests (a child fork exists, so self-service is not available unless the child fork is deleted, and then issues and PRs are lost).
4. Settings, General, Danger Zone, "Change repository visibility", Make private, type the repository name.
5. Fix what breaks: re-apply the three rulesets (needs a paid plan); re-grant the review apps (Codex, Augment, Claude, OpenHands) access to the repo; the install lines `pipx install git+https://github.com/IronbellyOrg/IronClaude`, `update.sh`, the Coder image and its pull of master now need a token or deploy key; docs, links in issues, `CLAUDE.md` fork rules, Orca's project id, issue watcher and project settings; check Actions minute allowance (CI runs 6 jobs per PR).
6. Verify: an unauthenticated `curl -I https://github.com/IronbellyOrg/IronClaude` returns 404; a clone without credentials fails; a PR runs CI and gets both reviews; the watcher claims an issue.
7. Leftover exposure: the public fork ironbelly/IronClaudeV5, existing clones and search caches keep what they have.
