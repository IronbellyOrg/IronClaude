b162498d9e6ac43458143138e558143f4bf44d17
# family probe for review r1-1 (reviewed pre-fix text: the saved review diff /tmp/c1-diff-T14-1-1.txt; the working tree was already being edited by the fixer when this probe was written)

## family unexpected-edge (F1.1, F1.2)
defect form: a failure inside the conclusion of a verb (record, result values, result file, contract, lock release) reaches a bare except that prints only the one-line unexpected stop: no result block, no contract, and an unguarded second lock release that can raise a traceback.
command: grep -n -E 'except Exception|_release\(|_conclude\(|write_contract\(|state.release\(' src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
before-output (from the saved review diff, same pattern; line numbers are diff lines):
  329:+    except Exception as error:
  410:+def _write_contract(ctx, values):
  425:+        state.write_contract(plan_run, state.contract_text(full))
  430:+def _release(ctx, status):
  432:+        state.release(ctx.run_dir / "run.lock", ctx.lock)
  436:+def _conclude(ctx, status, stop, fields):
  478:+            _write_contract(ctx, values)
  479:+    _release(ctx, status)
  493:+        line, block, exit_code = _conclude(ctx, status, stop, fields)
  494:+    except Exception:
  495:+        _release(ctx, "stop")
coupled sites: run_verb except path (print line, return 1), _conclude (record, _values, write_result, token check, _write_contract, _release), _release (state.release unlink, unguarded), _execute except path (typed errors to stop) and every verb path that ends a run.
after: (appended by the parent after the fix; same command over src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py)
after: 811:    except Exception as error:
after: 814:        except Exception:  # a typed error that cannot be turned into its stop is unexpected
after: 895:def _write_contract(ctx, values):
after: 910:        state.write_contract(plan_run, state.contract_text(full))
after: 915:def _release(ctx, status):
after: 922:            state.release(ctx.run_dir / "run.lock", held)
after: 927:def _conclude(ctx, status, stop, fields):
after: 969:            _write_contract(ctx, values)
after: 970:    _release(ctx, status)
after: 980:        _release(ctx, "stop")
after: 981:    except Exception:
after: 989:    except Exception:
after: 995:            except Exception:
after: 999:                _write_contract(ctx, values)
after: 1000:            except Exception:
after: 1018:        line, block, exit_code = _conclude(ctx, status, stop, fields)
after: 1019:    except Exception:
after: (same command, run against SB/scripts/iterclick.py after the fix pass)
after: 811:    except Exception as error:
after: 897:def _write_contract(ctx, values):
after: 912:        state.write_contract(plan_run, state.contract_text(full))
after: 917:def _release(ctx, status):
after: 924:            state.release(ctx.run_dir / "run.lock", held)
after: 929:def _conclude(ctx, status, stop, fields):
after: 971:            _write_contract(ctx, values)
after: 972:    _release(ctx, status)
after: 982:        _release(ctx, "stop")
after: 983:    except Exception:
after: 991:    except Exception:
after: 997:            except Exception:
after: 1001:                _write_contract(ctx, values)
after: 1002:            except Exception:
after: 1020:        line, block, exit_code = _conclude(ctx, status, stop, fields)
after: 1021:    except Exception:
after: (parent, final tree, same command over src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py; the earlier after block above is from the tree before the fixer's last change)
after: 811:    except Exception as error:
after: 897:def _write_contract(ctx, values):
after: 912:        state.write_contract(plan_run, state.contract_text(full))
after: 917:def _release(ctx, status):
after: 924:            state.release(ctx.run_dir / "run.lock", held)
after: 929:def _conclude(ctx, status, stop, fields):
after: 971:            _write_contract(ctx, values)
after: 972:    _release(ctx, status)
after: 982:        _release(ctx, "stop")
after: 983:    except Exception:
after: 991:    except Exception:
after: 997:            except Exception:
after: 1001:                _write_contract(ctx, values)
after: 1002:            except Exception:
after: 1020:        line, block, exit_code = _conclude(ctx, status, stop, fields)
after: 1021:    except Exception:
