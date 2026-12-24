09ed43e794633866aab6aa667e4bf81b7712edc1

family: rollback-group-project-owner
form: the way back leaves out the old version's owner list
command: grep -n -e allowed_owners docs/designs/issue-watcher-setup.md
after:
15:- Its owner is `IronbellyOrg` or `IronbellyGroup`. A computer may narrow this with `allowed_owners` in `~/.config/sup
19:Eligible projects switch themselves on after a passing first run; nobody has to list them. **This includes `Ironbelly
187:| Set `repo` to an owner outside the two, or add one to `allowed_owners` | Refused (`config_invalid`) |
290:**Before the first upgrade, check the roles.** The moment a computer runs the new version, a config with roles on th
295:2. **Take a baseline on each computer, with the installed version.** Run `superclaude issue-watch check-config --rol
296:3. **Settle the gaps.** One row per listed id of each of the three lists: holds the role, or does not. *Gates:* (a) 
306:- **The project belongs to `IronbellyGroup`:** it needs one thing more. The old version's built-in owner list is `Ir
543:`run-all` prints the result of each repository it considered and then one overall line. A repository outside the two
