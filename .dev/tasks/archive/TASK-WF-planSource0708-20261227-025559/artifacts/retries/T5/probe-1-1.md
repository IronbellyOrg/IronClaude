1d399481ff44f4da7aabfb817c1a7d2be800b71f
family=freeze-guard
form: a step that reads rows without the freeze guard
command: grep -n -E 'def |_guard\(\)' .dev/eval-workspaces/exp-finding-followups/steps.py
28:def _json(path, none=None):
32:def _rule():
36:def _packages(stage=None):
40:def _findings(stage=None):
45:def _issues():
49:def _file(kind, stage):
53:def _rows(kind, stage):
57:def _write(files):
73:def _guard():
78:def cases():
87:def snapshot():
88:    _guard()
94:def export():
101:def answer_packets(stage):
102:    _guard()
112:def collect(stage, role, packet, record):
115:    _guard()
149:def check_answers(stage):
150:    _guard()
179:def reader_packets(stage):
180:    _guard()
197:def check_packets(stage):
198:    _guard()
208:def freeze():
221:def verify(*served):
229:def decide():
230:    _guard()
239:def score():
240:    _guard()
268:def void():
coupled: tests
