a72e118b7f80346e9ee1a79074b5d5296f7e23a5
family: changelog-overbroad
defect form: a sentence that says any switched-on copy of the plugin is moved to the pin, although only the pinned catalog id `understand-anything@ironclaude` is.
command: git grep -n -F -e "keeps being moved to the pin" -- CHANGELOG.md docs/getting-started/installation.md src tests
before:
CHANGELOG.md:11:- An entry already in your settings, `true` or `false`, is left as it is, and a copy you have switched on keeps being moved to the pin.
coupled sites: none that state the rule too broadly. docs/getting-started/installation.md:458-460 says the plugin, once `understand-anything@ironclaude` is set to true, is installed at the pinned commit and a copy at another commit is updated; that sentence is about the pinned id only. docs/getting-started/installation.md:473-475 says the installer leaves the unpinned copy as it is.
after:
(no hit)
