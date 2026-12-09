bf4537f4aebb70ddc4b9983fcca0be69fd54aaec 929c1a8ad6e06b6e2b59b9f95753c16d84dbc25a
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
T18.AC1 unmet (T18.AC1@.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:167,188 with findings F2.1 F2.2)
T18.AC2 met (T18.AC2@.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:167,188)
F2.1 sev=blocking trigger=B2 ac=T18.AC1 at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:167 anchor=https://artificialanalysis.ai/models/caching row Alibaba Cloud | Qwen4 Max | $1.50 | - | $0.075 | - | $4.50 chk=n,y,n,n family=cached-input-caching-table fix=set cached_input 0.075 for Qwen 4 Max with the Alibaba Cloud row as the source first=A1 origin=late: the Qwen 4 Max cached_input row says AA prints no value but the live caching table prints 0.075.
F2.2 sev=blocking trigger=B2 ac=T18.AC1 at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:188 anchor=https://artificialanalysis.ai/models/caching row Zai | GLM-5.4 (Max) | $1.40 | - | $0.26 | - | $4.40 chk=n,y,n,n family=cached-input-caching-table fix=set cached_input 0.26 for GLM 5.4 with the Zai row as the source and note that Baseten and Mistral print 0.14 and Verda 0.18 first=A1 origin=late: the GLM 5.4 cached_input row says AA prints no value but the live caching table prints 0.26 for Zai.
F2.3 sev=minor trigger=none ac=T18.AC1 at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:202,206,212,216,219,225 anchor=none chk=n,n,n,n family=cached-input-chart-data fix=optional first=A1 origin=late: the model pages embedded chart data carries a cache hit price for six models the caching table does not list.
F2.1 resolved
F2.2 resolved
