9cd92cc4380971695a9b5c5a5465dc051ee00f9b
family=json-pair-message
defect: the stderr line says "json file not written" for a case where the json exists, or gives a report-specific reason for a json name conflict
command: grep -n -F -e "name space exhausted" -e "could not remove temp file" -- src/superclaude/cli/sweep/commands.py
before-output: 216:            f"[sweep publish] report name space exhausted: {output_dir}",;223:            f"[sweep publish] could not remove temp file {tmp}";
coupled sites: the pair_with branch of _publish (names list, commit point), the run caller line that prints the json message, tests/sweep/test_cli_contract.py taken-name and failing-publish tests
after: 219:            else f"report name space exhausted: {output_dir}";228:            f"[sweep publish] could not remove temp file {tmp}";
