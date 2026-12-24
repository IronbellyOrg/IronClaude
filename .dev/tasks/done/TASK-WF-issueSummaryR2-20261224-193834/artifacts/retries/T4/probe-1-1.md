2a0ab3428bef5a26c986187297bdfc902fc8716e

family: stale-aienv-comment
defect: a comment that calls a model list or constant ".aienv models" when it now holds a model that is not from .aienv
search: grep -n "aienv" tests/swarm/test_e2e_real_proxy.py
before:
  lines 6, 11, 12, 56, 76, 78, 93, 98, 115, 323, 347, 361, 392
coupled: line 56 (heading over MODEL_REASONER), lines 323 (reasoner test), 347 and 361 (four-model pool, fourth is muse-wonder-1.0). Lines 93, 98, 115 describe fixtures that accept any model name.
