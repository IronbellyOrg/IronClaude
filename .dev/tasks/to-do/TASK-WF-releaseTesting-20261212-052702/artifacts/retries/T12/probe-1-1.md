1c4f9e33a11d6260511abaf21d1adb4c40114007
family: injection-neutral
defect form: text from a step file or catalogue is neutralised against slots and markers by one pass of replacements that a repeated character can defeat
command: grep -n -F -e neutral -e 'a body slot' -e 'before the first create' src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh tests/skills/test_release_testing_file_tests.py
before:
file-tests.sh:892 file-tests.sh:893 file-tests.sh:894 file-tests.sh:960 file-tests.sh:963 file-tests.sh:1024 file-tests.sh:1025 file-tests.sh:1033 file-tests.sh:1039 file-tests.sh:1049 file-tests.sh:1176 
coupled sites: the unfilled-slot guard in cmd_rows, the comment above the create loop, every caller of neutral, the same neutralising of the catalogue cells
after: injection-neutral: file-tests.sh:893 file-tests.sh:894 file-tests.sh:895 file-tests.sh:962 file-tests.sh:965 file-tests.sh:1026 file-tests.sh:1027 file-tests.sh:1035 file-tests.sh:1041 file-tests.sh:1051 file-tests.sh:1188 file-tests.sh:1202 test_release_testing_file_tests.py:2975 test_release_testing_file_tests.py:2983
