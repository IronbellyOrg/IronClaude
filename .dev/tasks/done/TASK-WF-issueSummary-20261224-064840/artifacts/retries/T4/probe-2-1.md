dad577c70f8575b867b924ec86638edd2443d657
family: shard-move-claim
defect form: a text says a test that moves to another lane is refused, although a move between two lanes of one group is not a difference.
search: grep -n -E 'another lane|moves (into|between)|move between' docs/developer-guide/test-suite-and-ci.md
note: written after the attempt 3 edit, not before it; the before line is taken from attempt-2.diff.
before:
docs/developer-guide/test-suite-and-ci.md:92 (attempt 2) "moves to another lane or lane group is refused too"
coupled sites: the lead sentence that defines what is compared, docs/developer-guide/test-suite-and-ci.md:88
