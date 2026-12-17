ad5fd2939e39ccde05a155a9dbb90353dd165ab3
family: config-reader-faults
defect form: a fault of the team file other than the ones caught (here a RecursionError from deep nesting) falls to the catch-all and gives the wrong code and exit code
command: grep -n -E -e "except |_walk_token_shaped|json.loads|RecursionError" -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
before:
202:def _walk_token_shaped(value, where="$"):
206:            yield from _walk_token_shaped(item, f"{where}.{key}")
209:            yield from _walk_token_shaped(item, f"{where}[{index}]")
221:    except FileNotFoundError:
223:    except OSError:
228:        data = json.loads(path.read_bytes().decode("utf-8"))
229:    except (OSError, UnicodeDecodeError, ValueError):
233:    for where in _walk_token_shaped(data):
286:        data = json.loads(done.stdout)
287:    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
308:        except api.ClickUpError as error:
379:        except api.ClickUpError as error:
524:    except _Stop as stop:
528:    except (
549:    except SystemExit as exit_:
coupled sites: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:214-255 (read_config), the catch-all in probe()
family: missing-hidden-answer
defect form: a ClickUp error reason other than the two answer words is stored as an answer instead of stopping
command: grep -n -E -e "client.get_task|ClickUpError|_stop_for|answer" -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
before:
292:def _stop_for(api, error, step):
301:    """Make every read; return ``(raw answers, facts)``. Raises ``_Stop`` on a failed read."""
308:        except api.ClickUpError as error:
309:            raise _stop_for(api, error, step) from None
331:        parent = read("parent_task", client.get_task, args.parent_task, subtasks=True)
373:            facts[f"{label}_task_answer"] = "not_tested"
377:            client.get_task(task_id)
378:            answer = "found"
379:        except api.ClickUpError as error:
381:                raise _stop_for(api, error, f"{label}_task") from None
382:            answer = error.reason
383:        facts[f"{label}_task_answer"] = answer
384:        raw[f"task-{label}"] = {"answer": answer}
coupled sites: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:376-384 (the missing and hidden task reads), _stop_for
after (family config-reader-faults):
202:def _walk_token_shaped(value, where="$"):
206:            yield from _walk_token_shaped(item, f"{where}.{key}")
209:            yield from _walk_token_shaped(item, f"{where}[{index}]")
221:    except FileNotFoundError:
223:    except OSError:
228:        data = json.loads(path.read_bytes().decode("utf-8"))
229:    except (OSError, UnicodeDecodeError, ValueError, RecursionError):
230:        # RecursionError: a file under 64 KB can still nest deeper than the parser allows
235:        token_shaped = next(_walk_token_shaped(data), None)
236:    except RecursionError:
291:        data = json.loads(done.stdout)
292:    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
313:        except api.ClickUpError as error:
384:        except api.ClickUpError as error:
531:    except _Stop as stop:
535:    except (
556:    except SystemExit as exit_:
after (family missing-hidden-answer):
297:def _stop_for(api, error, step):
306:    """Make every read; return ``(raw answers, facts)``. Raises ``_Stop`` on a failed read."""
313:        except api.ClickUpError as error:
314:            raise _stop_for(api, error, step) from None
336:        parent = read("parent_task", client.get_task, args.parent_task, subtasks=True)
378:            facts[f"{label}_task_answer"] = "not_tested"
382:            client.get_task(task_id)
383:            answer = "found"
384:        except api.ClickUpError as error:
385:            # only the two answer words of the table are answers; any other reason
388:                raise _stop_for(api, error, f"{label}_task") from None
389:            answer = error.reason
390:        facts[f"{label}_task_answer"] = answer
391:        raw[f"task-{label}"] = {"answer": answer}
