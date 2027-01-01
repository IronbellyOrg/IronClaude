# Model and combination results

- No model was removed at preflight.
- The case documents and keys were written by `claude-opus-5-6`.

## Arms

| arm | seats | valid runs of attempted | blocking recall | all-defect recall | precision | false pass | false block | tokens | seconds, seats in parallel (derived) | seconds, seats summed | cost (USD, client estimate) | tokens of invalid runs | blocking recall against sonnet | blocking recall against sonnet55 | Pareto mark |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet | claude-sonnet-5-6 | 2 of 2 | 1.000 | 0.938 | 1.000 | 0.000 | not applicable | 19685 | 64.7 | 64.7 | 0.1416 | 0 | is the baseline | +0.000 [+0.000, +0.000] not resolved | not computed |
| sonnet55 | claude-sonnet-5-5 | 2 of 2 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 19388 | 69.4 | 69.4 | 0.1411 | 0 | +0.000 [+0.000, +0.000] not resolved | is the baseline | not computed |
| haiku | claude-haiku-5-5 | 2 of 2 | 0.875 | 0.875 | 0.944 | 0.000 | not applicable | 60863 | 334.7 | 334.7 | 0.0252 | 0 | -0.125 [-0.250, +0.000] not resolved | -0.125 [-0.250, +0.000] not resolved | not computed |
| sol | gpt-6.1-sol | 2 of 2 | 1.000 | 0.938 | 1.000 | 0.000 | not applicable | 14866 | 247.7 | 247.7 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| terra | gpt-6.1-terra | 2 of 2 | 1.000 | 1.000 | 0.854 | 0.000 | not applicable | 11866 | 196.2 | 196.2 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| luna | gpt-6-luna | 2 of 2 | 0.875 | 0.750 | 1.000 | 0.000 | not applicable | 8764 | 52.8 | 52.8 | not recorded | 0 | -0.125 [-0.250, +0.000] not resolved | -0.125 [-0.250, +0.000] not resolved | not computed |
| ember | muse-ember-1.1 | 2 of 2 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 21831 | 49.6 | 49.6 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| wonder | muse-wonder-1.0 | 2 of 2 | 1.000 | 0.938 | 0.938 | 0.000 | not applicable | 19414 | 64.8 | 64.8 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| qwen | qwen4-max | 2 of 2 | 1.000 | 0.938 | 1.000 | 0.000 | not applicable | 14955 | 84.2 | 84.2 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| grok | grok-4.7 | 2 of 2 | 1.000 | 0.938 | 1.000 | 0.000 | not applicable | 45194 | 456.8 | 456.8 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| wonder-sol-ember | muse-wonder-1.0, gpt-6.1-sol, muse-ember-1.1 | 2 of 2 | 1.000 | 1.000 | 0.950 | 0.000 | not applicable | 56112 | 247.7 | 362.1 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| ember-sonnet | muse-ember-1.1, claude-sonnet-5-6 | 2 of 2 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 41516 | 64.7 | 114.3 | not recorded | 0 | contains the baseline | +0.000 [+0.000, +0.000] not resolved | not computed |
| haiku-luna-luna | claude-haiku-5-5, gpt-6-luna, gpt-6-luna | 2 of 2 | 1.000 | 0.938 | 0.950 | 0.000 | not applicable | 77792 | 334.7 | 430.1 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| ember-luna-luna | muse-ember-1.1, gpt-6-luna, gpt-6-luna | 2 of 2 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 38760 | 59.4 | 145.1 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |
| haiku-qwen | claude-haiku-5-5, qwen4-max | 2 of 2 | 1.000 | 1.000 | 0.944 | 0.000 | not applicable | 75818 | 334.7 | 418.9 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | not computed |

## Comparisons with the baselines

| arm | baseline | measure | cases | mean difference | 95% interval |
| --- | --- | --- | --- | --- | --- |
| sonnet55 | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| sonnet55 | sonnet | all-defect recall | 2 | +0.062 | [+0.000, +0.125] |
| sonnet55 | sonnet | precision | 2 | +0.000 | [+0.000, +0.000] |
| sonnet55 | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| sonnet55 | sonnet | tokens | 2 | -296.500 | [-894.000, +301.000] |
| sonnet55 | sonnet | seconds, seats in parallel (derived) | 2 | +4.704 | [-1.706, +11.113] |
| sonnet55 | sonnet | seconds, seats summed | 2 | +4.704 | [-1.706, +11.113] |
| sonnet55 | sonnet | cost (USD, client estimate) | 2 | -0.000 | [-0.006, +0.006] |
| haiku | sonnet | blocking recall | 2 | -0.125 | [-0.250, +0.000] |
| haiku | sonnet | all-defect recall | 2 | -0.062 | [-0.125, +0.000] |
| haiku | sonnet | precision | 2 | -0.056 | [-0.111, +0.000] |
| haiku | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| haiku | sonnet | tokens | 2 | +41178.000 | [+24479.000, +57877.000] |
| haiku | sonnet | seconds, seats in parallel (derived) | 2 | +270.021 | [+71.709, +468.333] |
| haiku | sonnet | seconds, seats summed | 2 | +270.021 | [+71.709, +468.333] |
| haiku | sonnet | cost (USD, client estimate) | 2 | -0.116 | [-0.124, -0.109] |
| sol | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet | all-defect recall | 2 | +0.000 | [-0.125, +0.125] |
| sol | sonnet | precision | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet | tokens | 2 | -4818.500 | [-7139.000, -2498.000] |
| sol | sonnet | seconds, seats in parallel (derived) | 2 | +183.014 | [+50.244, +315.784] |
| sol | sonnet | seconds, seats summed | 2 | +183.014 | [+50.244, +315.784] |
| sol | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| terra | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| terra | sonnet | all-defect recall | 2 | +0.062 | [+0.000, +0.125] |
| terra | sonnet | precision | 2 | -0.146 | [-0.182, -0.111] |
| terra | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| terra | sonnet | tokens | 2 | -7818.500 | [-10427.000, -5210.000] |
| terra | sonnet | seconds, seats in parallel (derived) | 2 | +131.575 | [-19.772, +282.921] |
| terra | sonnet | seconds, seats summed | 2 | +131.575 | [-19.772, +282.921] |
| terra | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| luna | sonnet | blocking recall | 2 | -0.125 | [-0.250, +0.000] |
| luna | sonnet | all-defect recall | 2 | -0.188 | [-0.250, -0.125] |
| luna | sonnet | precision | 2 | +0.000 | [+0.000, +0.000] |
| luna | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| luna | sonnet | tokens | 2 | -10921.500 | [-12561.000, -9282.000] |
| luna | sonnet | seconds, seats in parallel (derived) | 2 | -11.874 | [-24.551, +0.803] |
| luna | sonnet | seconds, seats summed | 2 | -11.874 | [-24.551, +0.803] |
| luna | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| ember | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| ember | sonnet | all-defect recall | 2 | +0.062 | [+0.000, +0.125] |
| ember | sonnet | precision | 2 | +0.000 | [+0.000, +0.000] |
| ember | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| ember | sonnet | tokens | 2 | +2146.000 | [+138.000, +4154.000] |
| ember | sonnet | seconds, seats in parallel (derived) | 2 | -15.006 | [-18.775, -11.236] |
| ember | sonnet | seconds, seats summed | 2 | -15.006 | [-18.775, -11.236] |
| ember | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| wonder | sonnet | all-defect recall | 2 | +0.000 | [-0.125, +0.125] |
| wonder | sonnet | precision | 2 | -0.062 | [-0.125, +0.000] |
| wonder | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| wonder | sonnet | tokens | 2 | -271.000 | [-1175.000, +633.000] |
| wonder | sonnet | seconds, seats in parallel (derived) | 2 | +0.100 | [-9.449, +9.649] |
| wonder | sonnet | seconds, seats summed | 2 | +0.100 | [-9.449, +9.649] |
| wonder | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| qwen | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet | all-defect recall | 2 | +0.000 | [-0.125, +0.125] |
| qwen | sonnet | precision | 2 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet | tokens | 2 | -4730.000 | [-5037.000, -4423.000] |
| qwen | sonnet | seconds, seats in parallel (derived) | 2 | +19.554 | [+12.846, +26.262] |
| qwen | sonnet | seconds, seats summed | 2 | +19.554 | [+12.846, +26.262] |
| qwen | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| grok | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| grok | sonnet | all-defect recall | 2 | +0.000 | [-0.125, +0.125] |
| grok | sonnet | precision | 2 | +0.000 | [+0.000, +0.000] |
| grok | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| grok | sonnet | tokens | 2 | +25509.000 | [+23180.000, +27838.000] |
| grok | sonnet | seconds, seats in parallel (derived) | 2 | +392.129 | [+362.293, +421.966] |
| grok | sonnet | seconds, seats summed | 2 | +392.129 | [+362.293, +421.966] |
| grok | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder-sol-ember | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet | all-defect recall | 2 | +0.062 | [+0.000, +0.125] |
| wonder-sol-ember | sonnet | precision | 2 | -0.050 | [-0.100, +0.000] |
| wonder-sol-ember | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet | tokens | 2 | +36426.500 | [+30058.000, +42795.000] |
| wonder-sol-ember | sonnet | seconds, seats in parallel (derived) | 2 | +183.014 | [+50.244, +315.784] |
| wonder-sol-ember | sonnet | seconds, seats summed | 2 | +297.415 | [+153.872, +440.957] |
| wonder-sol-ember | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-luna-luna | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet | all-defect recall | 2 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet | precision | 2 | -0.050 | [-0.100, +0.000] |
| haiku-luna-luna | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet | tokens | 2 | +58107.500 | [+41277.000, +74938.000] |
| haiku-luna-luna | sonnet | seconds, seats in parallel (derived) | 2 | +270.021 | [+71.709, +468.333] |
| haiku-luna-luna | sonnet | seconds, seats summed | 2 | +365.471 | [+166.796, +564.145] |
| haiku-luna-luna | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| ember-luna-luna | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet | all-defect recall | 2 | +0.062 | [+0.000, +0.125] |
| ember-luna-luna | sonnet | precision | 2 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet | tokens | 2 | +19075.500 | [+16936.000, +21215.000] |
| ember-luna-luna | sonnet | seconds, seats in parallel (derived) | 2 | -5.217 | [-11.236, +0.803] |
| ember-luna-luna | sonnet | seconds, seats summed | 2 | +80.444 | [+76.313, +84.575] |
| ember-luna-luna | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-qwen | sonnet | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet | all-defect recall | 2 | +0.062 | [+0.000, +0.125] |
| haiku-qwen | sonnet | precision | 2 | -0.056 | [-0.111, +0.000] |
| haiku-qwen | sonnet | false pass | 2 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet | tokens | 2 | +56133.000 | [+37655.000, +74611.000] |
| haiku-qwen | sonnet | seconds, seats in parallel (derived) | 2 | +270.021 | [+71.709, +468.333] |
| haiku-qwen | sonnet | seconds, seats summed | 2 | +354.228 | [+140.932, +567.524] |
| haiku-qwen | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| sonnet | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| sonnet | sonnet55 | all-defect recall | 2 | -0.062 | [-0.125, +0.000] |
| sonnet | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| sonnet | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| sonnet | sonnet55 | tokens | 2 | +296.500 | [-301.000, +894.000] |
| sonnet | sonnet55 | seconds, seats in parallel (derived) | 2 | -4.704 | [-11.113, +1.706] |
| sonnet | sonnet55 | seconds, seats summed | 2 | -4.704 | [-11.113, +1.706] |
| sonnet | sonnet55 | cost (USD, client estimate) | 2 | +0.000 | [-0.006, +0.006] |
| haiku | sonnet55 | blocking recall | 2 | -0.125 | [-0.250, +0.000] |
| haiku | sonnet55 | all-defect recall | 2 | -0.125 | [-0.250, +0.000] |
| haiku | sonnet55 | precision | 2 | -0.056 | [-0.111, +0.000] |
| haiku | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| haiku | sonnet55 | tokens | 2 | +41474.500 | [+25373.000, +57576.000] |
| haiku | sonnet55 | seconds, seats in parallel (derived) | 2 | +265.317 | [+73.415, +457.220] |
| haiku | sonnet55 | seconds, seats summed | 2 | +265.317 | [+73.415, +457.220] |
| haiku | sonnet55 | cost (USD, client estimate) | 2 | -0.116 | [-0.130, -0.102] |
| sol | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet55 | all-defect recall | 2 | -0.062 | [-0.125, +0.000] |
| sol | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet55 | tokens | 2 | -4522.000 | [-6245.000, -2799.000] |
| sol | sonnet55 | seconds, seats in parallel (derived) | 2 | +178.310 | [+51.949, +304.671] |
| sol | sonnet55 | seconds, seats summed | 2 | +178.310 | [+51.949, +304.671] |
| sol | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| terra | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| terra | sonnet55 | all-defect recall | 2 | +0.000 | [+0.000, +0.000] |
| terra | sonnet55 | precision | 2 | -0.146 | [-0.182, -0.111] |
| terra | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| terra | sonnet55 | tokens | 2 | -7522.000 | [-9533.000, -5511.000] |
| terra | sonnet55 | seconds, seats in parallel (derived) | 2 | +126.871 | [-18.066, +271.807] |
| terra | sonnet55 | seconds, seats summed | 2 | +126.871 | [-18.066, +271.807] |
| terra | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| luna | sonnet55 | blocking recall | 2 | -0.125 | [-0.250, +0.000] |
| luna | sonnet55 | all-defect recall | 2 | -0.250 | [-0.375, -0.125] |
| luna | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| luna | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| luna | sonnet55 | tokens | 2 | -10625.000 | [-12862.000, -8388.000] |
| luna | sonnet55 | seconds, seats in parallel (derived) | 2 | -16.578 | [-35.664, +2.508] |
| luna | sonnet55 | seconds, seats summed | 2 | -16.578 | [-35.664, +2.508] |
| luna | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| ember | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| ember | sonnet55 | all-defect recall | 2 | +0.000 | [+0.000, +0.000] |
| ember | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| ember | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| ember | sonnet55 | tokens | 2 | +2442.500 | [+1032.000, +3853.000] |
| ember | sonnet55 | seconds, seats in parallel (derived) | 2 | -19.709 | [-22.350, -17.069] |
| ember | sonnet55 | seconds, seats summed | 2 | -19.709 | [-22.350, -17.069] |
| ember | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| wonder | sonnet55 | all-defect recall | 2 | -0.062 | [-0.125, +0.000] |
| wonder | sonnet55 | precision | 2 | -0.062 | [-0.125, +0.000] |
| wonder | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| wonder | sonnet55 | tokens | 2 | +25.500 | [-1476.000, +1527.000] |
| wonder | sonnet55 | seconds, seats in parallel (derived) | 2 | -4.604 | [-20.562, +11.355] |
| wonder | sonnet55 | seconds, seats summed | 2 | -4.604 | [-20.562, +11.355] |
| wonder | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| qwen | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet55 | all-defect recall | 2 | -0.062 | [-0.125, +0.000] |
| qwen | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet55 | tokens | 2 | -4433.500 | [-4724.000, -4143.000] |
| qwen | sonnet55 | seconds, seats in parallel (derived) | 2 | +14.850 | [+14.552, +15.148] |
| qwen | sonnet55 | seconds, seats summed | 2 | +14.850 | [+14.552, +15.148] |
| qwen | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| grok | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| grok | sonnet55 | all-defect recall | 2 | -0.062 | [-0.125, +0.000] |
| grok | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| grok | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| grok | sonnet55 | tokens | 2 | +25805.500 | [+22879.000, +28732.000] |
| grok | sonnet55 | seconds, seats in parallel (derived) | 2 | +387.425 | [+351.179, +423.672] |
| grok | sonnet55 | seconds, seats summed | 2 | +387.425 | [+351.179, +423.672] |
| grok | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder-sol-ember | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet55 | all-defect recall | 2 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet55 | precision | 2 | -0.050 | [-0.100, +0.000] |
| wonder-sol-ember | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet55 | tokens | 2 | +36723.000 | [+30952.000, +42494.000] |
| wonder-sol-ember | sonnet55 | seconds, seats in parallel (derived) | 2 | +178.310 | [+51.949, +304.671] |
| wonder-sol-ember | sonnet55 | seconds, seats summed | 2 | +292.711 | [+155.578, +429.844] |
| wonder-sol-ember | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| ember-sonnet | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| ember-sonnet | sonnet55 | all-defect recall | 2 | +0.000 | [+0.000, +0.000] |
| ember-sonnet | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| ember-sonnet | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| ember-sonnet | sonnet55 | tokens | 2 | +22127.500 | [+19245.000, +25010.000] |
| ember-sonnet | sonnet55 | seconds, seats in parallel (derived) | 2 | -4.704 | [-11.113, +1.706] |
| ember-sonnet | sonnet55 | seconds, seats summed | 2 | +44.944 | [+39.308, +50.579] |
| ember-sonnet | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-luna-luna | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet55 | all-defect recall | 2 | -0.062 | [-0.125, +0.000] |
| haiku-luna-luna | sonnet55 | precision | 2 | -0.050 | [-0.100, +0.000] |
| haiku-luna-luna | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet55 | tokens | 2 | +58404.000 | [+42171.000, +74637.000] |
| haiku-luna-luna | sonnet55 | seconds, seats in parallel (derived) | 2 | +265.317 | [+73.415, +457.220] |
| haiku-luna-luna | sonnet55 | seconds, seats summed | 2 | +360.767 | [+168.502, +553.031] |
| haiku-luna-luna | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| ember-luna-luna | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet55 | all-defect recall | 2 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet55 | precision | 2 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet55 | tokens | 2 | +19372.000 | [+17830.000, +20914.000] |
| ember-luna-luna | sonnet55 | seconds, seats in parallel (derived) | 2 | -9.921 | [-22.350, +2.508] |
| ember-luna-luna | sonnet55 | seconds, seats summed | 2 | +75.740 | [+73.462, +78.018] |
| ember-luna-luna | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-qwen | sonnet55 | blocking recall | 2 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet55 | all-defect recall | 2 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet55 | precision | 2 | -0.056 | [-0.111, +0.000] |
| haiku-qwen | sonnet55 | false pass | 2 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet55 | tokens | 2 | +56429.500 | [+38549.000, +74310.000] |
| haiku-qwen | sonnet55 | seconds, seats in parallel (derived) | 2 | +265.317 | [+73.415, +457.220] |
| haiku-qwen | sonnet55 | seconds, seats summed | 2 | +349.524 | [+142.638, +556.411] |
| haiku-qwen | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |

## Blocking recall tests

| arm | baseline | cases | cases won / lost | sign test p | p after Holm correction | detectable change (unadjusted normal approximation) | smallest two-sided sign-test p at this case count | first Holm threshold | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Per case

| arm | case | valid runs of attempted | blocking recall | all-defect recall | precision | false pass | false block | tokens | seconds, seats in parallel (derived) | seconds, seats summed | cost (USD, client estimate) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet | S1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18213 | 56.4 | 56.4 | 0.1271 |
| sonnet | T1 | 1 of 1 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 21157 | 72.9 | 72.9 | 0.1560 |
| sonnet55 | S1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 17319 | 54.7 | 54.7 | 0.1207 |
| sonnet55 | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 21458 | 84.0 | 84.0 | 0.1615 |
| haiku | S1 | 1 of 1 | 1.000 | 1.000 | 0.889 | 0.000 | not applicable | 42692 | 128.1 | 128.1 | 0.0185 |
| haiku | T1 | 1 of 1 | 0.750 | 0.750 | 1.000 | 0.000 | not applicable | 79034 | 541.3 | 541.3 | 0.0319 |
| sol | S1 | 1 of 1 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 11074 | 106.6 | 106.6 | not recorded |
| sol | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18659 | 388.7 | 388.7 | not recorded |
| terra | S1 | 1 of 1 | 1.000 | 1.000 | 0.818 | 0.000 | not applicable | 7786 | 36.6 | 36.6 | not recorded |
| terra | T1 | 1 of 1 | 1.000 | 1.000 | 0.889 | 0.000 | not applicable | 15947 | 355.8 | 355.8 | not recorded |
| luna | S1 | 1 of 1 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 8931 | 57.2 | 57.2 | not recorded |
| luna | T1 | 1 of 1 | 0.750 | 0.625 | 1.000 | 0.000 | not applicable | 8596 | 48.4 | 48.4 | not recorded |
| ember | S1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18351 | 37.6 | 37.6 | not recorded |
| ember | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 25311 | 61.7 | 61.7 | not recorded |
| wonder | S1 | 1 of 1 | 1.000 | 0.875 | 0.875 | 0.000 | not applicable | 18846 | 66.0 | 66.0 | not recorded |
| wonder | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 19982 | 63.5 | 63.5 | not recorded |
| qwen | S1 | 1 of 1 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 13176 | 69.2 | 69.2 | not recorded |
| qwen | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 16734 | 99.2 | 99.2 | not recorded |
| grok | S1 | 1 of 1 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 46051 | 478.3 | 478.3 | not recorded |
| grok | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 44337 | 435.2 | 435.2 | not recorded |
| wonder-sol-ember | S1 | 1 of 1 | 1.000 | 1.000 | 0.900 | 0.000 | not applicable | 48271 | 106.6 | 210.2 | not recorded |
| wonder-sol-ember | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 63952 | 388.7 | 513.9 | not recorded |
| ember-sonnet | S1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 36564 | 56.4 | 94.0 | not recorded |
| ember-sonnet | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 46468 | 72.9 | 134.6 | not recorded |
| haiku-luna-luna | S1 | 1 of 1 | 1.000 | 1.000 | 0.900 | 0.000 | not applicable | 59490 | 128.1 | 223.2 | not recorded |
| haiku-luna-luna | T1 | 1 of 1 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 96095 | 541.3 | 637.1 | not recorded |
| ember-luna-luna | S1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 35149 | 57.2 | 132.7 | not recorded |
| ember-luna-luna | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 42372 | 61.7 | 157.5 | not recorded |
| haiku-qwen | S1 | 1 of 1 | 1.000 | 1.000 | 0.889 | 0.000 | not applicable | 55868 | 128.1 | 197.3 | not recorded |
| haiku-qwen | T1 | 1 of 1 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 95768 | 541.3 | 640.5 | not recorded |

## Limits

- A join of seat findings is not the full `/sc:spec-panel` or `/sc:reflect` pipeline: those add ledgers and debate, and `review caller-eval` measures them.
- Arms that share a model are not independent of each other.
- A wrong finding that two seats both report counts twice against precision, unless it matches a key item.
- No repeated-Sonnet control was run, because the seating rule does not allow Sonnet twice, so no combination's gain is separated from the gain of extra calls.
- The answer keys are model-written.
- Cost is a client-side estimate from Claude Code, not a bill; it reads `not recorded` when a call has no list or managed price.
