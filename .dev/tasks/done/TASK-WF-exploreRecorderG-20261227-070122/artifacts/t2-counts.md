argv: bash /tmp/counts-p2.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=67 of=105 truncated=no
raw: .dev/evidence/TASK-WF-exploreRecorderG-20261227-070122/t2-counts-20261227T072844Z-4b260028.log sha256=4b26002845822125cb06582846778cb28c5b18e1a275d4b67439813181b38f22 bytes=13858 lines=105 redactions=0
@@ raw 1-20 sha256=a627412e3661039ac40146c2e6a4a03acc8932df94dabe53229aa92859df5151
### probe-p2.py
===== 490ea005
types {'last-prompt': 128, 'custom-title': 126, 'agent-name': 126, 'mode': 126, 'permission-mode': 126, 'api-request-route': 130, 'attachment': 748, 'file-history-snapshot': 2, 'user': 209, 'atis-latch': 126, 'api-request-shape': 2, 'api-request-blob': 11, 'api-request': 159, 'call-started': 130, 'tools-used': 9, 'assistant': 215, 'file-history-delta': 15, 'api-error-line': 1, 'cost-state': 3, 'queue-operation': 2, 'session-owner': 1, 'system': 1}
system subtypes {'stop_hook_summary': 1}
cost-state keys ['hasUnknownModelCost', 'modelUsage', 'sessionId', 'startTime', 'totalAPIDuration', 'totalAPIDurationWithoutRetries', 'totalCostUSD', 'totalDuration', 'totalLinesAdded', 'totalLinesRemoved', 'totalToolDuration', 'type']
api-request keys ['base', 'cacheControl', 'echoWireToolInputs', 'id', 'keep', 'params', 'querySource', 'requestDigest', 'sessionId', 'shapeHash', 'tail', 'thread', 'timestamp', 'type', 'version']
api-request-blob keys ['hash', 'message', 'sessionId', 'type']
api-request-shape keys ['sessionId', 'shape', 'shapeHash', 'timestamp', 'type', 'version']
api-request-route keys ['credential', 'provider', 'sessionId', 'type']
call-started keys ['input', 'lastRowUuid', 'name', 'promptUuid', 'sessionId', 'timestamp', 'toolUseId', 'type']
tools-used keys ['sessionId', 'tools', 'type']
queue-operation keys ['operation', 'sessionId', 'timestamp', 'type']
total at line 2347 numbers {'totalCostUSD': 28.719029999999993, 'totalAPIDuration': 1378458, 'totalAPIDurationWithoutRetries': 1377362, 'totalToolDuration': 198420, 'totalLinesAdded': 1571, 'totalLinesRemoved': 95, 'totalDuration': 1913214, 'startTime': 1798324154768}
   glm-5.4 {'inputTokens': 438756, 'outputTokens': 103986, 'thinkingTokens': 0, 'cacheReadInputTokens': 47851200, 'cacheCreationInputTokens': 0, 'cacheCreationEphemeral5mInputTokens': 0, 'cacheCreationEphemeral1hInputTokens': 0, 'webSearchRequests': 0, 'costUSD': 28.719029999999993}
   main replies up to here 151 {'tokens_in': 438756, 'tokens_cache_read': 47851200, 'tokens_cache_write': 0, 'tokens_out': 103986}
total at line 2350 numbers {'totalCostUSD': 28.719029999999993, 'totalAPIDuration': 1378458, 'totalAPIDurationWithoutRetries': 1377362, 'totalToolDuration': 198420, 'totalLinesAdded': 1571, 'totalLinesRemoved': 95, 'totalDuration': 1913282, 'startTime': 1798324154768}
   glm-5.4 {'inputTokens': 438756, 'outputTokens': 103986, 'thinkingTokens': 0, 'cacheReadInputTokens': 47851200, 'cacheCreationInputTokens': 0, 'cacheCreationEphemeral5mInputTokens': 0, 'cacheCreationEphemeral1hInputTokens': 0, 'webSearchRequests': 0, 'costUSD': 28.719029999999993}
   main replies up to here 151 {'tokens_in': 438756, 'tokens_cache_read': 47851200, 'tokens_cache_write': 0, 'tokens_out': 103986}
total at line 2395 numbers {'totalCostUSD': 31.206613999999995, 'totalAPIDuration': 1383240, 'totalAPIDurationWithoutRetries': 1382141, 'totalToolDuration': 198420, 'totalLinesAdded': 1571, 'totalLinesRemoved': 95, 'totalDuration': 1923383, 'startTime': 1798324154768}
   glm-5.4 {'inputTokens': 438756, 'outputTokens': 103986, 'thinkingTokens': 0, 'cacheReadInputTokens': 47851200, 'cacheCreationInputTokens': 0, 'cacheCreationEphemeral5mInputTokens': 0, 'cacheCreationEphemeral1hInputTokens': 0, 'webSearchRequests': 0, 'costUSD': 28.719029999999993}
@@ raw 45-49 sha256=adf1e15691ca69cc6b013d2051945838749bbe6011b189dfff34c052e341bfd1
===== 34b1a79e
compact at line 2818 {'preTokens': 369284, 'postTokens': 35371, 'cumulativeDroppedTokens': 333913, 'durationMs': 83575, 'preCompactOrganizationsCoverStart': False}
types {'last-prompt': 171, 'custom-title': 170, 'agent-name': 170, 'mode': 170, 'permission-mode': 170, 'api-request-route': 171, 'attachment': 1110, 'file-history-snapshot': 2, 'user': 396, 'atis-latch': 170, 'api-request-shape': 3, 'api-request-blob': 272, 'api-request': 274, 'call-started': 150, 'tools-used': 9, 'assistant': 475, 'file-history-delta': 8, 'system': 108, 'compact-summary-line': 1, 'api-error-line': 1, 'cost-state': 2}
system subtypes {'stop_hook_summary': 107, 'compact_boundary': 1}
cost-state keys ['hasUnknownModelCost', 'modelUsage', 'sessionId', 'startTime', 'totalAPIDuration', 'totalAPIDurationWithoutRetries', 'totalCostUSD', 'totalDuration', 'totalLinesAdded', 'totalLinesRemoved', 'totalToolDuration', 'type']
@@ raw 64-105 sha256=35a8e08c487fdd9dbc228ef6ae58b7bad6a2ee1565c05812c62623e46a8cdd4a
helper links 117 links without a file 0
files under subagents 235 suffixes {'meta.json': 117, 'jsonl': 117, 'jsonl.record': 1} compact files 0 nested folders 1
helper notices {'api-error-line': 2}
### probe2-p2.py
===== 490ea005
main: replies 152 request records 159 by source {'repl_main_thread:outputStyle:custom': 158, 'sdk': 1}
main: request ids matching no reply {'repl_main_thread:outputStyle:custom': 158, 'sdk': 1}
assistant keys ['apiBlockIndex', 'apiErrorIsTransient', 'apiErrorParams', 'apiErrorStatus', 'apiErrorType', 'attributionMcpServer', 'attributionMcpTool', 'attributionPlugin', 'attributionSkill', 'cwd', 'effort', 'entrypoint', 'error', 'failedResponseHadNoToolCall', 'gitBranch', 'isApiErrorMessage', 'isSidechain', 'madeBy', 'message', 'parentUuid', 'perTurnEffort', 'promptCacheRequested', 'requestRef', 'requestedModel', 'sessionId', 'session_id', 'thinkingDurationMs', 'timestamp', 'toolInputStreamMs', 'type', 'userType', 'uuid', 'version', 'wireToolInputs']
request id prefix 404646 reply id prefix 202612
===== 33970e3d
main: replies 86 request records 86 by source {'repl_main_thread:outputStyle:custom': 86}
main: request ids matching no reply {'repl_main_thread:outputStyle:custom': 86}
assistant keys ['apiBlockIndex', 'attributionMcpServer', 'attributionMcpTool', 'attributionSkill', 'cwd', 'effort', 'entrypoint', 'gitBranch', 'isSidechain', 'madeBy', 'message', 'parentUuid', 'perTurnEffort', 'promptCacheRequested', 'requestRef', 'requestedModel', 'sessionId', 'session_id', 'thinkingDurationMs', 'timestamp', 'toolInputStreamMs', 'type', 'userType', 'uuid', 'version', 'wireToolInputs']
request id prefix 2e47e6 reply id prefix 202612
===== 34b1a79e
main: replies 274 request records 274 by source {'repl_main_thread:outputStyle:custom': 274}
main: request ids matching no reply {'repl_main_thread:outputStyle:custom': 274}
assistant keys ['apiBlockIndex', 'apiError', 'apiErrorParams', 'attributionPlugin', 'attributionSkill', 'cwd', 'effort', 'entrypoint', 'error', 'gitBranch', 'isApiErrorMessage', 'isSidechain', 'madeBy', 'message', 'parentUuid', 'perTurnEffort', 'promptCacheRequested', 'requestRef', 'requestedModel', 'sessionId', 'session_id', 'slug', 'streamCutCause', 'thinkingDurationMs', 'timestamp', 'toolInputStreamMs', 'type', 'userType', 'uuid', 'version', 'wireIngestContext', 'wireToolInputs']
request id prefix 1a5d50 reply id prefix msg
helpers: {'files where requests != replies': 0, 'requests': 1275, 'replies': 1275} by source {'agent:custom': 1275}
other entries ['model... .record']
top folders of the session ['subagents', 'tool-results']
### probe3-p2.py
===== 490ea005
first reply {'in': 68633, 'cache_read': 704, 'cache_write': 0, 'out': 286}
last three replies [{'in': 660, 'cache_read': 433280, 'cache_write': 0, 'out': 250}, {'in': 824, 'cache_read': 433920, 'cache_write': 0, 'out': 41}, {'in': 2, 'cache_read': 0, 'cache_write': 621885, 'out': 4}]
largest context (in+read+write) 621887
error notice line 2346 status 429 type rate_limit_error streamCut False
request records no reply points at 7 at lines [2339, 2340, 2341, 2342, 2343, 2344, 2345]
===== 33970e3d
first reply {'in': 68661, 'cache_read': 704, 'cache_write': 0, 'out': 354}
last three replies [{'in': 194, 'cache_read': 255552, 'cache_write': 0, 'out': 411}, {'in': 761, 'cache_read': 255744, 'cache_write': 0, 'out': 968}, {'in': 1613, 'cache_read': 256448, 'cache_write': 0, 'out': 640}]
largest context (in+read+write) 258061
request records no reply points at 0 at lines []
===== 34b1a79e
first reply {'in': 2, 'cache_read': 0, 'cache_write': 96374, 'out': 189}
last three replies [{'in': 2, 'cache_read': 223079, 'cache_write': 336, 'out': 771}, {'in': 2, 'cache_read': 223415, 'cache_write': 844, 'out': 1553}, {'in': 4, 'cache_read': 224259, 'cache_write': 2211, 'out': 492}]
largest context (in+read+write) 366789
compaction summary characters 23876 at line 2828
error notice line 2861 status None type None streamCut True
request records no reply points at 0 at lines []
compact boundary line 2818 reply before {'in': 2, 'cache_read': 364758, 'cache_write': 2029, 'out': 1674} reply after {'in': 2, 'cache_read': 42112, 'cache_write': 78606, 'out': 8}
