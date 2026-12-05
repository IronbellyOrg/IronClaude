36b6ddff66ac8042debb86e0c138a3f19508a4b6
family settings-reader-recursion (from review r1-1, finding F1.1)
defect form: json.loads on file or gh output raises an exception type the reader does not catch
command: grep -n -E 'json.loads|except ' src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
before:
  123:        except subprocess.TimeoutExpired:
  125:        except OSError as exc:
  295:        data = json.loads(path.read_text(encoding="utf-8"))
  296:    except (OSError, ValueError):
  334:    except OSError:
  360:        data = json.loads(out)
  361:    except ValueError:
  403:        data = json.loads(out)
  404:    except ValueError:
  421:        rows = json.loads(out)
  422:    except ValueError:
  548:    except SystemExit as exc:
coupled sites: _read_json_object (line 295-296) and its docstring 'never raises'; load_watcher_settings callers of _read_json_object; read_issue, read_approval and label_state each call json.loads on gh output
after:
  123:        except subprocess.TimeoutExpired:
  125:        except OSError as exc:
  291:        return json.loads(text)
  292:    except (ValueError, RecursionError):
  302:    except (OSError, ValueError):
  340:    except OSError:
  545:    except SystemExit as exc:
