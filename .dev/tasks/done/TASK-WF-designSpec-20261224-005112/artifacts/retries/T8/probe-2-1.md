09ed43e794633866aab6aa667e4bf81b7712edc1

family: rollback-project-without-list
form: the way back assumes every project has a list file
command: grep -n -e 'Going back' docs/designs/issue-watcher-setup.md
before:
302:**Going back.** Until the lists are deleted the old version still works for old configs. It refuses a config that was generated without a list (`config_invalid`), while its sweep can still say clean: a person adds `approvers_source` to such a config by hand. That works only while the lists exist.
coupled: none (section 3.7 says no list file is added for a new project)
after:
302:**Going back.** Until the lists are deleted the old version still works for old configs. It refuses a config that was generated without a list (`config_invalid`), while its sweep can still say clean. For a project that has one of the three list files, a person adds `approvers_source` to such a config by hand; that works only while the lists exist. A project the new version set up without a list (a new `IronbellyGroup` one, for example) has no list file: on the old version give it a local `approvers_file` (section 3), or switch it off.
