9a7e0d9aeb2485f70373b595f1090ab3a0aa390a
family: idrules-uuid
defect form: a made-up form the module allows (the made-up UUID) is split into tokens by the token scan, and each part is rejected by the integer rule
command: grep -n -E -e "_MADE_UP_UUID|_UUID|_TOKEN|_token_ok|_FOUR_DIGITS" -- tests/skills/iteration_clickup/idrules.py
before:
30:_UUID = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
31:_MADE_UP_UUID = re.compile(r"^00000000-0000-4000-8000-0000000000[0-9]{2}$")
32:_TOKEN = re.compile(r"[A-Za-z0-9_]+")
33:_FOUR_DIGITS = re.compile(r"[0-9]{4}")
36:def _token_ok(token):
61:    for uuid in _UUID.findall(text):
62:        if not _MADE_UP_UUID.match(uuid):
64:    for token in _TOKEN.findall(text):
65:        if _FOUR_DIGITS.search(token) and not _token_ok(token):
coupled sites: idrules.py:10 (docstring allowing the form), idrules.py:36-44 (_token_ok), idrules.py:61-66 (UUID check then token loop); tests/skills/iteration_clickup/fixtures/recorded/task-with-subtasks.json (the two made-up UUIDs)
after:
30:_UUID = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
31:_MADE_UP_UUID = re.compile(r"^00000000-0000-4000-8000-0000000000[0-9]{2}$")
32:_TOKEN = re.compile(r"[A-Za-z0-9_]+")
33:_FOUR_DIGITS = re.compile(r"[0-9]{4}")
36:def _token_ok(token):
61:    for uuid in _UUID.findall(text):
62:        if not _MADE_UP_UUID.match(uuid):
65:    for token in _TOKEN.findall(_UUID.sub(" ", text)):
66:        if _FOUR_DIGITS.search(token) and not _token_ok(token):
