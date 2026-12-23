f516b5987d7104e95032f5dfbf8a24067575147d
family jev-uncaught-error: a bad reply raises instead of being recorded.
search: grep -n -E 'except|\.get\(' .dev/issues/1104/research/run.py
before: 190:                or str(raw.get("created_at")) >= spec["created_before"]
before: 199:                    "title": raw.get("title") or "",
before: 200:                    "state": str(raw.get("state", "")).upper(),
before: 201:                    "url": raw.get("html_url") or "",
before: 202:                    "body": raw.get("body") or "",
before: 310:        except ValueError:
before: 314:        if event.get("type") == "assistant":
before: 315:            model = (event.get("message") or {}).get("model")
before: 318:        elif event.get("type") == "result":
before: 326:    usage = (result or {}).get("usage") or {}
before: 330:        if type(usage.get(key)) is int
before: 332:    duration = (result or {}).get("duration_ms")
before: 335:    if result and result.get("subtype") == "error_max_turns":
before: 337:    elif code != 0 or not result or result.get("is_error"):
before: 350:        call.reply = str(result.get("result") or "")
before: 403:    except OSError as error:
before: 431:    url, key = (os.environ.get(name, "") for name in JEV_VARS)
before: 441:    except urllib.error.HTTPError as error:  # the body may echo the request: drop it
before: 443:    except (urllib.error.URLError, socket.timeout, OSError, ValueError) as error:
before: 448:    usage = reply.get("usage") or {}
before: 452:        if type(usage.get(f"{name}_tokens")) is int
before: 454:    call.served = [reply["model"]] if reply.get("model") else []
before: 455:    answers = reply.get("answers") or {}
before: 457:        value = (answers.get(qid) or {}).get("noul")
before: 465:    if reply.get("model") != model:
before: 500:    missing = [name for name in CLAUDE_VARS + JEV_VARS if not os.environ.get(name)]
before: 600:    except Stop as stop:
coupled: call_jev; cmd_probe; the later Jev arm.
after: 446:        http.client.HTTPException,  # a cut-off body or a broken status line
after: 458:        call.status, call.reason = "invalid", "the reply has the wrong shape"
