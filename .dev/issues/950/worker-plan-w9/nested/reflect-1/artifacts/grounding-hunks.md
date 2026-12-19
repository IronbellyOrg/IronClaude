### src/superclaude/core/WORKER-CONTRACT.md:116-120

```text
- A semantic change is a substantive change of the progress token, the contract file or the transcript content. A message arrival or a repeated identical read is not one.
- Starting values: startup grace 10 minutes; a read-only probe after 10 minutes with no semantic change; a named state or an L5 report by 15 minutes after the last semantic change; an unreachable report after 10 minutes of continuous `unverifiable`.

| State | Trigger | Response |
|---|---|---|
```

### src/superclaude/core/WORKER-CONTRACT.md:131-135

```text
| S10 settled | `worker_done` received | None |
| S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11 |
| S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition, with retry/failover completion positively established | L1, then **API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart on this error |

**Answers and acks.** The coordinator never resends a mailbox copy of an answer; the worker confirms each answer with an ack line (WC-12). The ack timeline, from the moment the answer is sent:
```

### src/superclaude/core/WORKER-CONTRACT.md:305-307

```text
### WC-16. Coordinator loop

The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged an [line cut at 400 chars for the brief; full line in the file]
```

### src/superclaude/core/WORKER-CONTRACT.md:153-155

```text
|---|---|---|---|
| L0 observe | Watch only | Always | None |
| L1 probe | Read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat` | A trigger fired | Every sweep; at most 2 costly probes per triggered worker per sweep |
```

### tests/skills/test_worker_contract.py:212-222

```python
    "liveness-sweep-and-states": (
        None,
        [
            "at most once every 5 minutes, the coordinator runs one sweep",
            "A message arrival or a repeated identical read is not one",
            "| S9 finished but unreported | Contract present, the brief has no `Command:` line after the step that wrote it,",
            "Token unchanged for W while heartbeats arrive, or the S3 trigger fires;",
            "| S10 settled |",
            "| S11 unknown |",
        ],
    ),
```

### tests/skills/test_worker_contract.py:856-867

```python
def _check_rule(text: str, rule: str) -> None:
    if rule.startswith("api-error-"):
        heading = "**API-error continuation.**"
        assert text.count(heading) == 1, "API-error rule must have one owned subsection"
        text = text.split(heading, 1)[1].split("**The resume note.**", 1)[0]
    ident, phrases = RULE_PHRASES[rule]
    for phrase in phrases:
        assert phrase in text, f"{rule}: missing phrase {phrase!r}"
    if ident is not None:
        assert any(
            ident in line and phrases[0] in line for line in text.splitlines()
        ), f"{rule}: {ident} is not stated on the line carrying {phrases[0]!r}"
```

### tests/skills/test_worker_contract.py:1012-1014

```python
@pytest.mark.parametrize("rule", sorted(RULE_PHRASES))
def test_contract_states_rule(rule):
    _check_rule(_contract(), rule)
```

### tests/skills/test_worker_contract.py:1172-1175

```python
def _patched_copy(tmp_path, monkeypatch, text: str) -> None:
    copy = tmp_path / "WORKER-CONTRACT.md"
    copy.write_text(text, encoding="utf-8")
    monkeypatch.setattr(_THIS, "CONTRACT_PATH", copy)
```

### tests/skills/test_worker_contract.py:1241-1248

```python
@pytest.mark.parametrize("rule", sorted(RULE_PHRASES))
def test_rule_check_fails_when_rule_removed(rule, tmp_path, monkeypatch):
    text = _contract()
    for phrase in RULE_PHRASES[rule][1]:
        text = text.replace(phrase, "")
    _patched_copy(tmp_path, monkeypatch, text)
    with pytest.raises(AssertionError):
        _check_rule(_contract(), rule)
```
