aa4b874ab99fc077471cc1a04ec9b88bcc264d32
family: path-cleaning
defect form: the path rule cleans a word only by its last punctuation mark and one `:line` ending, so wrapping emphasis marks, other line-number forms and web addresses without a scheme are not handled
command: grep -n -E -e '_LINE_NUMBER|"://"|_PATH_BREAK|"\*" in word' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
605:_PATH_BREAK = re.compile(r"[\s`\"'()\[\]<>{},;|]+")
606:_LINE_NUMBER = re.compile(r":\d+(?:-\d+)?$")
618:        for word in _PATH_BREAK.split(text or ""):
619:            if "://" in word:
621:            word = _LINE_NUMBER.sub("", word.rstrip(".:!?"))
624:            if "*" in word or "?" in word:
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py:612-626 (the function extract_paths, the only user of the three patterns); .dev/eval-workspaces/exp-claim-preflight/test_collect.py:753-793 (the path tests, which get the new cases). No other code cleans paths.
after:
605:_PATH_BREAK = re.compile(r"[\s`\"'()\[\]<>{},;|]+")
606:_LINE_NUMBER = re.compile(r"(?::\d+(?:[-:]\d+)?|#L\d+(?:C\d+)?(?:-L?\d+(?:C\d+)?)?)$")
629:        for word in _PATH_BREAK.split(text or ""):
630:            if "://" in word or word.lower().lstrip("*_~").startswith("www."):
632:            word = _LINE_NUMBER.sub("", _bare(word))
635:            if "*" in word or "?" in word:
