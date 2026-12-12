9a39d9750502b07fa77e49367093d88981a0dbdc
family: token-exposure
defect form: a call that can raise an exception whose text holds the token (or a header value) is not wrapped, so the exception escapes without the closed reason word and without from None
command: grep -n -E -e "except |raise |_transport" -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
before:
21:or the token (every raise is ``from None``).
79:    except AttributeError:
93:        self._transport = transport
120:            raise ValueError(f"method {method!r} is not allowed")
124:            raise ValueError("a time-entry path is not allowed")
126:            raise ClickUpError("not_allowed")
128:            raise ClickUpError("not_allowed")
131:            raise ClickUpError("not_allowed")
134:            raise ClickUpError("auth")
148:                with self._transport(req, timeout=TIMEOUT_SECONDS) as resp:
151:            except urllib.error.HTTPError as exc:
154:            except (
160:                raise ClickUpError("unknown" if write else "network") from None
166:            except (UnicodeDecodeError, ValueError):
167:                raise ClickUpError("unknown" if write else "bad_response") from None
168:        raise ClickUpError("rate_limited")  # pragma: no cover
176:        except Exception:  # noqa: BLE001  (closing a body must never hide the answer)
180:            raise ClickUpError("auth") from None
184:                raise ClickUpError("rate_limited", retry_at) from None
188:            raise ClickUpError("unknown" if write else f"http_{code}") from None
189:        raise ClickUpError(f"http_{code}") from None
199:        except (TypeError, ValueError):
202:            except (TypeError, ValueError):
218:            raise ClickUpError("rate_limited", self._resume_at) from None
coupled sites: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:148 (the transport call and its except clause), src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:20-21 (the docstring claim that no exception carries the token)
after:
21:or the token (every raise is ``from None``).
79:    except AttributeError:
93:        self._transport = transport
120:            raise ValueError(f"method {method!r} is not allowed")
124:            raise ValueError("a time-entry path is not allowed")
126:            raise ClickUpError("not_allowed")
128:            raise ClickUpError("not_allowed")
131:            raise ClickUpError("not_allowed")
134:            raise ClickUpError("auth")
148:                with self._transport(req, timeout=TIMEOUT_SECONDS) as resp:
151:            except urllib.error.HTTPError as exc:
154:            except (
163:                raise ClickUpError("unknown" if write else "network") from None
169:            except (UnicodeDecodeError, ValueError):
170:                raise ClickUpError("unknown" if write else "bad_response") from None
171:        raise ClickUpError("rate_limited")  # pragma: no cover
179:        except Exception:  # noqa: BLE001  (closing a body must never hide the answer)
183:            raise ClickUpError("auth") from None
187:                raise ClickUpError("rate_limited", retry_at) from None
191:            raise ClickUpError("unknown" if write else f"http_{code}") from None
192:        raise ClickUpError(f"http_{code}") from None
202:        except (TypeError, ValueError):
205:            except (TypeError, ValueError):
221:            raise ClickUpError("rate_limited", self._resume_at) from None
