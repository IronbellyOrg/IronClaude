0de8a256b44cf24a11f9f4a87c396d32fa42495f
family g3c3-cover-owner
defect form: a cover or owner cell of a gap-3 claim row still names #891 as an open owner of the build after the evidence shows it closed
command: grep -n -F -e 'owner of the build' -e '#891 (S-43) owner' -- .dev/issues/761/gap-coverage-761.draft.md
before: 563,580,601,1191,1210,1233, (draft lines; only the lines inside gap-3, 541 to 629, are in scope)
coupled sites: the T7 change record of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md for draft line 563 (it lists the cover cell as changed) and the T7 line of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt (the gap-3 hash depends on the row)
after: 563,580,601,1191,1210,1233, (line 563 now says was the owner until it closed)
