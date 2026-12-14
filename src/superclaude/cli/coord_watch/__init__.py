"""The change watcher: the third engine module (issue 1347).

It reads the sweep module's payload in the same tick, compares it with the last state it delivered
and sends at most one ``[SWEEP-CHANGE]`` wake. This package holds no command of its own: the engine
runs it through ``superclaude engine tick``.
"""
