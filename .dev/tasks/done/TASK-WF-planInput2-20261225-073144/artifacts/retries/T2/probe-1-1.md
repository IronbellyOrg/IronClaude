6fda5b3b6fad9366c292082c93c9af68fe0b3df6
family: helper-discovery-uncounted
defect form: a path through the helper log read that leaves candidates neither read nor counted and writes no row
command: grep -n -e "_helper_request_runs(" -e "except FileNotFoundError" -e "tail.readable:" -e "budget.spent()" src/superclaude/cli/sweep/probes.py
before:
  1408:        if budget is not None and budget.spent():
  1475:    except FileNotFoundError:
  1518:    except FileNotFoundError:
  1525:def _helper_request_runs(
  1540:        if budget is not None and budget.spent():
  3500:        except FileNotFoundError:
  3511:            if budget is not None and budget.spent():
  3525:            if since is not None and tail.readable:
  3526:                runs, unread, unlisted = _helper_request_runs(
coupled sites: the one call site in _read_transcripts (the budget skip before a session log and the readable test after it) and the two folder scans of _helper_run_logs; tests/sweep/test_api_retry.py gains one test per path
after: 1408:        if budget is not None and budget.spent():
after: 1475:    except FileNotFoundError:
after: 1503:                except FileNotFoundError:
after: 1522:                except FileNotFoundError:
after: 1524:    except FileNotFoundError:
after: 1531:def _helper_request_runs(
after: 1553:        if budget is not None and budget.spent():
after: 3513:        except FileNotFoundError:
after: 3524:            if budget is not None and budget.spent():
after: 3537:                    _, unread, unlisted = _helper_request_runs(
after: 3545:                runs, unread, unlisted = _helper_request_runs(
after: 3546:                    path, folder, since, budget, read=tail.readable
after: 3557:                tail.ask_coverage_unknown or not tail.readable
