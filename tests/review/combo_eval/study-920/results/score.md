# Model and combination results

- No model was removed at preflight.
- The case documents and keys were written by `claude-opus-5-6`.

## Arms

| arm | seats | valid runs of attempted | blocking recall | all-defect recall | precision | false pass | false block | tokens | seconds, seats in parallel (derived) | seconds, seats summed | cost (USD, client estimate) | tokens of invalid runs | blocking recall against sonnet | blocking recall against sonnet55 | Pareto mark |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet | claude-sonnet-5-6 | 36 of 36 | 1.000 | 0.983 | 1.000 | 0.000 | 0.000 | 18911 | 67.6 | 67.6 | 0.1147 | 0 | is the baseline | +0.008 [+0.000, +0.025] not resolved | yes |
| sonnet55 | claude-sonnet-5-5 | 36 of 36 | 0.992 | 0.979 | 1.000 | 0.000 | 0.000 | 21536 | 92.1 | 92.1 | 0.1435 | 0 | -0.008 [-0.025, +0.000] not resolved | is the baseline | no |
| haiku | claude-haiku-5-5 | 32 of 36 | 0.968 | 0.975 | 0.907 | 0.000 | 0.250 | 43540 | 153.8 | 153.8 | 0.0177 | 161545 | -0.032 [-0.065, -0.009] not resolved | -0.023 [-0.056, +0.000] not resolved | no |
| sol | gpt-6.1-sol | 36 of 36 | 1.000 | 0.942 | 0.997 | 0.000 | 0.000 | 11200 | 111.2 | 111.2 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.008 [+0.000, +0.025] not resolved | yes |
| terra | gpt-6.1-terra | 36 of 36 | 0.983 | 0.938 | 0.937 | 0.000 | 0.000 | 7399 | 28.8 | 28.8 | not recorded | 0 | -0.017 [-0.050, +0.000] not resolved | -0.008 [-0.050, +0.025] not resolved | yes |
| luna | gpt-6-luna | 36 of 36 | 0.808 | 0.708 | 0.988 | 0.000 | 0.000 | 8639 | 55.9 | 55.9 | not recorded | 0 | -0.192 [-0.292, -0.100] worse | -0.183 [-0.283, -0.092] not resolved | yes |
| ember | muse-ember-1.1 | 36 of 36 | 0.983 | 0.963 | 0.902 | 0.000 | 0.167 | 24190 | 58.5 | 58.5 | not recorded | 0 | -0.017 [-0.042, +0.000] not resolved | -0.008 [-0.025, +0.000] not resolved | yes |
| wonder | muse-wonder-1.0 | 36 of 36 | 0.992 | 0.967 | 0.881 | 0.000 | 0.500 | 20233 | 83.7 | 83.7 | not recorded | 0 | -0.008 [-0.025, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | yes |
| qwen | qwen4-max | 35 of 36 | 0.967 | 0.946 | 0.935 | 0.000 | 0.167 | 19395 | 140.8 | 140.8 | not recorded | 14278 | -0.033 [-0.075, +0.000] not resolved | -0.025 [-0.050, +0.000] not resolved | no |
| grok | grok-4.7 | 33 of 36 | 0.983 | 0.921 | 0.973 | 0.000 | 0.000 | not recorded | 636.7 | 636.7 | not recorded | not recorded | -0.017 [-0.050, +0.000] not resolved | -0.008 [-0.025, +0.000] not resolved | not computed |
| wonder-sol-ember | muse-wonder-1.0, gpt-6.1-sol, muse-ember-1.1 | 36 of 36 | 1.000 | 0.975 | 0.878 | 0.000 | 0.500 | 55623 | 138.1 | 253.3 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.008 [+0.000, +0.025] not resolved | no |
| ember-sonnet | muse-ember-1.1, claude-sonnet-5-6 | 36 of 36 | 1.000 | 0.992 | 0.903 | 0.000 | 0.167 | 43101 | 76.8 | 126.1 | not recorded | 0 | contains the baseline | +0.008 [+0.000, +0.025] not resolved | no |
| haiku-luna-luna | claude-haiku-5-5, gpt-6-luna, gpt-6-luna | 32 of 36 | 0.991 | 0.986 | 0.895 | 0.000 | 0.250 | 60695 | 161.4 | 258.6 | not recorded | 231128 | -0.009 [-0.028, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | no |
| ember-luna-luna | muse-ember-1.1, gpt-6-luna, gpt-6-luna | 36 of 36 | 1.000 | 0.975 | 0.889 | 0.000 | 0.333 | 41341 | 72.5 | 163.1 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.008 [+0.000, +0.025] not resolved | no |
| haiku-qwen | claude-haiku-5-5, qwen4-max | 32 of 36 | 0.991 | 0.991 | 0.897 | 0.000 | 0.500 | 63419 | 189.2 | 302.8 | not recorded | 240964 | -0.009 [-0.028, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | no |

## Comparisons with the baselines

| arm | baseline | measure | cases | mean difference | 95% interval |
| --- | --- | --- | --- | --- | --- |
| sonnet55 | sonnet | blocking recall | 10 | -0.008 | [-0.025, +0.000] |
| sonnet55 | sonnet | all-defect recall | 10 | -0.004 | [-0.021, +0.013] |
| sonnet55 | sonnet | precision | 10 | +0.000 | [+0.000, +0.000] |
| sonnet55 | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| sonnet55 | sonnet | false block | 2 | +0.000 | [+0.000, +0.000] |
| sonnet55 | sonnet | tokens | 12 | +2625.000 | [+443.583, +5047.444] |
| sonnet55 | sonnet | seconds, seats in parallel (derived) | 12 | +24.527 | [-4.429, +56.415] |
| sonnet55 | sonnet | seconds, seats summed | 12 | +24.527 | [-4.429, +56.415] |
| sonnet55 | sonnet | cost (USD, client estimate) | 12 | +0.029 | [+0.010, +0.050] |
| haiku | sonnet | blocking recall | 9 | -0.032 | [-0.065, -0.009] |
| haiku | sonnet | all-defect recall | 9 | -0.007 | [-0.039, +0.028] |
| haiku | sonnet | precision | 9 | -0.047 | [-0.086, -0.018] |
| haiku | sonnet | false pass | 9 | +0.000 | [+0.000, +0.000] |
| haiku | sonnet | false block | 2 | +0.250 | [+0.000, +0.500] |
| haiku | sonnet | tokens | 11 | +24575.212 | [+19557.242, +30427.030] |
| haiku | sonnet | seconds, seats in parallel (derived) | 11 | +85.145 | [+42.281, +136.404] |
| haiku | sonnet | seconds, seats summed | 11 | +85.145 | [+42.281, +136.404] |
| haiku | sonnet | cost (USD, client estimate) | 11 | -0.097 | [-0.106, -0.088] |
| sol | sonnet | blocking recall | 10 | +0.000 | [+0.000, +0.000] |
| sol | sonnet | all-defect recall | 10 | -0.042 | [-0.079, -0.004] |
| sol | sonnet | precision | 10 | -0.003 | [-0.009, +0.000] |
| sol | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| sol | sonnet | false block | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet | tokens | 12 | -7710.528 | [-9014.806, -5824.889] |
| sol | sonnet | seconds, seats in parallel (derived) | 12 | +43.573 | [+12.501, +81.368] |
| sol | sonnet | seconds, seats summed | 12 | +43.573 | [+12.501, +81.368] |
| sol | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| terra | sonnet | blocking recall | 10 | -0.017 | [-0.050, +0.000] |
| terra | sonnet | all-defect recall | 10 | -0.046 | [-0.083, -0.008] |
| terra | sonnet | precision | 10 | -0.069 | [-0.100, -0.040] |
| terra | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| terra | sonnet | false block | 2 | +0.000 | [+0.000, +0.000] |
| terra | sonnet | tokens | 12 | -11512.056 | [-12513.889, -10587.194] |
| terra | sonnet | seconds, seats in parallel (derived) | 12 | -38.777 | [-58.187, -26.708] |
| terra | sonnet | seconds, seats summed | 12 | -38.777 | [-58.187, -26.708] |
| terra | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| luna | sonnet | blocking recall | 10 | -0.192 | [-0.292, -0.100] |
| luna | sonnet | all-defect recall | 10 | -0.275 | [-0.313, -0.242] |
| luna | sonnet | precision | 10 | -0.012 | [-0.030, +0.000] |
| luna | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| luna | sonnet | false block | 2 | +0.000 | [+0.000, +0.000] |
| luna | sonnet | tokens | 12 | -10271.833 | [-11454.056, -9211.167] |
| luna | sonnet | seconds, seats in parallel (derived) | 12 | -11.695 | [-38.788, +12.880] |
| luna | sonnet | seconds, seats summed | 12 | -11.695 | [-38.788, +12.880] |
| luna | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| ember | sonnet | blocking recall | 10 | -0.017 | [-0.042, +0.000] |
| ember | sonnet | all-defect recall | 10 | -0.021 | [-0.050, +0.004] |
| ember | sonnet | precision | 10 | -0.007 | [-0.018, +0.000] |
| ember | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| ember | sonnet | false block | 2 | +0.167 | [+0.000, +0.333] |
| ember | sonnet | tokens | 12 | +5278.861 | [+2125.694, +9100.889] |
| ember | sonnet | seconds, seats in parallel (derived) | 12 | -9.115 | [-32.563, +11.126] |
| ember | sonnet | seconds, seats summed | 12 | -9.115 | [-32.563, +11.126] |
| ember | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder | sonnet | blocking recall | 10 | -0.008 | [-0.025, +0.000] |
| wonder | sonnet | all-defect recall | 10 | -0.017 | [-0.046, +0.008] |
| wonder | sonnet | precision | 10 | -0.031 | [-0.052, -0.012] |
| wonder | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| wonder | sonnet | false block | 2 | +0.500 | [+0.000, +1.000] |
| wonder | sonnet | tokens | 12 | +1321.806 | [-2274.528, +5790.556] |
| wonder | sonnet | seconds, seats in parallel (derived) | 12 | +16.055 | [-20.796, +58.833] |
| wonder | sonnet | seconds, seats summed | 12 | +16.055 | [-20.796, +58.833] |
| wonder | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| qwen | sonnet | blocking recall | 10 | -0.033 | [-0.075, +0.000] |
| qwen | sonnet | all-defect recall | 10 | -0.037 | [-0.075, -0.004] |
| qwen | sonnet | precision | 10 | -0.022 | [-0.053, +0.000] |
| qwen | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet | false block | 2 | +0.167 | [+0.000, +0.333] |
| qwen | sonnet | tokens | 12 | +484.597 | [-3375.222, +5988.500] |
| qwen | sonnet | seconds, seats in parallel (derived) | 12 | +73.234 | [+38.779, +120.413] |
| qwen | sonnet | seconds, seats summed | 12 | +73.234 | [+38.779, +120.413] |
| qwen | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| grok | sonnet | blocking recall | 10 | -0.017 | [-0.050, +0.000] |
| grok | sonnet | all-defect recall | 10 | -0.063 | [-0.104, -0.021] |
| grok | sonnet | precision | 10 | -0.027 | [-0.051, -0.006] |
| grok | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| grok | sonnet | false block | 1 | +0.000 | [+0.000, +0.000] |
| grok | sonnet | tokens | - | not recorded | not recorded |
| grok | sonnet | seconds, seats in parallel (derived) | 11 | +567.736 | [+470.192, +687.494] |
| grok | sonnet | seconds, seats summed | 11 | +567.736 | [+470.192, +687.494] |
| grok | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder-sol-ember | sonnet | blocking recall | 10 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet | all-defect recall | 10 | -0.008 | [-0.037, +0.017] |
| wonder-sol-ember | sonnet | precision | 10 | -0.034 | [-0.053, -0.017] |
| wonder-sol-ember | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet | false block | 2 | +0.500 | [+0.000, +1.000] |
| wonder-sol-ember | sonnet | tokens | 12 | +36711.861 | [+30508.806, +44198.444] |
| wonder-sol-ember | sonnet | seconds, seats in parallel (derived) | 12 | +70.447 | [+32.661, +113.745] |
| wonder-sol-ember | sonnet | seconds, seats summed | 12 | +185.726 | [+139.907, +238.886] |
| wonder-sol-ember | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-luna-luna | sonnet | blocking recall | 9 | -0.009 | [-0.028, +0.000] |
| haiku-luna-luna | sonnet | all-defect recall | 9 | +0.005 | [-0.023, +0.032] |
| haiku-luna-luna | sonnet | precision | 9 | -0.061 | [-0.092, -0.033] |
| haiku-luna-luna | sonnet | false pass | 9 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet | false block | 2 | +0.250 | [+0.000, +0.500] |
| haiku-luna-luna | sonnet | tokens | 11 | +41730.030 | [+36521.712, +47824.121] |
| haiku-luna-luna | sonnet | seconds, seats in parallel (derived) | 11 | +92.695 | [+49.169, +143.259] |
| haiku-luna-luna | sonnet | seconds, seats summed | 11 | +189.945 | [+144.134, +243.525] |
| haiku-luna-luna | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| ember-luna-luna | sonnet | blocking recall | 10 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet | all-defect recall | 10 | -0.008 | [-0.037, +0.017] |
| ember-luna-luna | sonnet | precision | 10 | -0.022 | [-0.038, -0.008] |
| ember-luna-luna | sonnet | false pass | 10 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet | false block | 2 | +0.333 | [+0.000, +0.667] |
| ember-luna-luna | sonnet | tokens | 12 | +22430.361 | [+18947.306, +26614.278] |
| ember-luna-luna | sonnet | seconds, seats in parallel (derived) | 12 | +4.875 | [-22.450, +30.858] |
| ember-luna-luna | sonnet | seconds, seats summed | 12 | +95.457 | [+66.923, +123.555] |
| ember-luna-luna | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-qwen | sonnet | blocking recall | 9 | -0.009 | [-0.028, +0.000] |
| haiku-qwen | sonnet | all-defect recall | 9 | +0.009 | [-0.014, +0.037] |
| haiku-qwen | sonnet | precision | 9 | -0.059 | [-0.105, -0.020] |
| haiku-qwen | sonnet | false pass | 9 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet | false block | 2 | +0.500 | [+0.000, +1.000] |
| haiku-qwen | sonnet | tokens | 11 | +44454.530 | [+35699.712, +54697.561] |
| haiku-qwen | sonnet | seconds, seats in parallel (derived) | 11 | +120.573 | [+69.205, +178.864] |
| haiku-qwen | sonnet | seconds, seats summed | 11 | +234.164 | [+165.541, +313.127] |
| haiku-qwen | sonnet | cost (USD, client estimate) | - | not recorded | not recorded |
| sonnet | sonnet55 | blocking recall | 10 | +0.008 | [+0.000, +0.025] |
| sonnet | sonnet55 | all-defect recall | 10 | +0.004 | [-0.013, +0.021] |
| sonnet | sonnet55 | precision | 10 | +0.000 | [+0.000, +0.000] |
| sonnet | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| sonnet | sonnet55 | false block | 2 | +0.000 | [+0.000, +0.000] |
| sonnet | sonnet55 | tokens | 12 | -2625.000 | [-5065.778, -446.694] |
| sonnet | sonnet55 | seconds, seats in parallel (derived) | 12 | -24.527 | [-56.552, +4.391] |
| sonnet | sonnet55 | seconds, seats summed | 12 | -24.527 | [-56.552, +4.391] |
| sonnet | sonnet55 | cost (USD, client estimate) | 12 | -0.029 | [-0.050, -0.010] |
| haiku | sonnet55 | blocking recall | 9 | -0.023 | [-0.056, +0.000] |
| haiku | sonnet55 | all-defect recall | 9 | -0.002 | [-0.037, +0.037] |
| haiku | sonnet55 | precision | 9 | -0.047 | [-0.086, -0.018] |
| haiku | sonnet55 | false pass | 9 | +0.000 | [+0.000, +0.000] |
| haiku | sonnet55 | false block | 2 | +0.250 | [+0.000, +0.500] |
| haiku | sonnet55 | tokens | 11 | +21710.606 | [+18110.212, +25701.000] |
| haiku | sonnet55 | seconds, seats in parallel (derived) | 11 | +58.875 | [+35.442, +93.462] |
| haiku | sonnet55 | seconds, seats summed | 11 | +58.875 | [+35.442, +93.462] |
| haiku | sonnet55 | cost (USD, client estimate) | 11 | -0.129 | [-0.147, -0.111] |
| sol | sonnet55 | blocking recall | 10 | +0.008 | [+0.000, +0.025] |
| sol | sonnet55 | all-defect recall | 10 | -0.037 | [-0.071, -0.008] |
| sol | sonnet55 | precision | 10 | -0.003 | [-0.009, +0.000] |
| sol | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| sol | sonnet55 | false block | 2 | +0.000 | [+0.000, +0.000] |
| sol | sonnet55 | tokens | 12 | -10335.528 | [-13386.861, -7114.028] |
| sol | sonnet55 | seconds, seats in parallel (derived) | 12 | +19.046 | [-16.075, +61.410] |
| sol | sonnet55 | seconds, seats summed | 12 | +19.046 | [-16.075, +61.410] |
| sol | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| terra | sonnet55 | blocking recall | 10 | -0.008 | [-0.050, +0.025] |
| terra | sonnet55 | all-defect recall | 10 | -0.042 | [-0.079, -0.008] |
| terra | sonnet55 | precision | 10 | -0.069 | [-0.100, -0.040] |
| terra | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| terra | sonnet55 | false block | 2 | +0.000 | [+0.000, +0.000] |
| terra | sonnet55 | tokens | 12 | -14137.056 | [-16424.361, -12067.972] |
| terra | sonnet55 | seconds, seats in parallel (derived) | 12 | -63.303 | [-91.446, -41.565] |
| terra | sonnet55 | seconds, seats summed | 12 | -63.303 | [-91.446, -41.565] |
| terra | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| luna | sonnet55 | blocking recall | 10 | -0.183 | [-0.283, -0.092] |
| luna | sonnet55 | all-defect recall | 10 | -0.271 | [-0.300, -0.246] |
| luna | sonnet55 | precision | 10 | -0.012 | [-0.030, +0.000] |
| luna | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| luna | sonnet55 | false block | 2 | +0.000 | [+0.000, +0.000] |
| luna | sonnet55 | tokens | 12 | -12896.833 | [-15186.583, -10760.556] |
| luna | sonnet55 | seconds, seats in parallel (derived) | 12 | -36.222 | [-67.552, -5.964] |
| luna | sonnet55 | seconds, seats summed | 12 | -36.222 | [-67.552, -5.964] |
| luna | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| ember | sonnet55 | blocking recall | 10 | -0.008 | [-0.025, +0.000] |
| ember | sonnet55 | all-defect recall | 10 | -0.017 | [-0.042, +0.000] |
| ember | sonnet55 | precision | 10 | -0.007 | [-0.018, +0.000] |
| ember | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| ember | sonnet55 | false block | 2 | +0.167 | [+0.000, +0.333] |
| ember | sonnet55 | tokens | 12 | +2653.861 | [+477.417, +4941.083] |
| ember | sonnet55 | seconds, seats in parallel (derived) | 12 | -33.641 | [-57.270, -19.092] |
| ember | sonnet55 | seconds, seats summed | 12 | -33.641 | [-57.270, -19.092] |
| ember | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder | sonnet55 | blocking recall | 10 | +0.000 | [+0.000, +0.000] |
| wonder | sonnet55 | all-defect recall | 10 | -0.013 | [-0.037, +0.000] |
| wonder | sonnet55 | precision | 10 | -0.031 | [-0.052, -0.012] |
| wonder | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| wonder | sonnet55 | false block | 2 | +0.500 | [+0.000, +1.000] |
| wonder | sonnet55 | tokens | 12 | -1303.194 | [-3770.639, +1486.667] |
| wonder | sonnet55 | seconds, seats in parallel (derived) | 12 | -8.472 | [-38.908, +24.691] |
| wonder | sonnet55 | seconds, seats summed | 12 | -8.472 | [-38.908, +24.691] |
| wonder | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| qwen | sonnet55 | blocking recall | 10 | -0.025 | [-0.050, +0.000] |
| qwen | sonnet55 | all-defect recall | 10 | -0.033 | [-0.071, +0.000] |
| qwen | sonnet55 | precision | 10 | -0.022 | [-0.053, +0.000] |
| qwen | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| qwen | sonnet55 | false block | 2 | +0.167 | [+0.000, +0.333] |
| qwen | sonnet55 | tokens | 12 | -2140.403 | [-5361.139, +2010.833] |
| qwen | sonnet55 | seconds, seats in parallel (derived) | 12 | +48.707 | [+9.272, +92.996] |
| qwen | sonnet55 | seconds, seats summed | 12 | +48.707 | [+9.272, +92.996] |
| qwen | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| grok | sonnet55 | blocking recall | 10 | -0.008 | [-0.025, +0.000] |
| grok | sonnet55 | all-defect recall | 10 | -0.058 | [-0.100, -0.021] |
| grok | sonnet55 | precision | 10 | -0.027 | [-0.051, -0.006] |
| grok | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| grok | sonnet55 | false block | 1 | +0.000 | [+0.000, +0.000] |
| grok | sonnet55 | tokens | - | not recorded | not recorded |
| grok | sonnet55 | seconds, seats in parallel (derived) | 11 | +548.087 | [+442.333, +670.527] |
| grok | sonnet55 | seconds, seats summed | 11 | +548.087 | [+442.333, +670.527] |
| grok | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| wonder-sol-ember | sonnet55 | blocking recall | 10 | +0.008 | [+0.000, +0.025] |
| wonder-sol-ember | sonnet55 | all-defect recall | 10 | -0.004 | [-0.033, +0.017] |
| wonder-sol-ember | sonnet55 | precision | 10 | -0.034 | [-0.053, -0.017] |
| wonder-sol-ember | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| wonder-sol-ember | sonnet55 | false block | 2 | +0.500 | [+0.000, +1.000] |
| wonder-sol-ember | sonnet55 | tokens | 12 | +34086.861 | [+29134.167, +39813.083] |
| wonder-sol-ember | sonnet55 | seconds, seats in parallel (derived) | 12 | +45.920 | [+16.146, +83.338] |
| wonder-sol-ember | sonnet55 | seconds, seats summed | 12 | +161.199 | [+125.908, +203.134] |
| wonder-sol-ember | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| ember-sonnet | sonnet55 | blocking recall | 10 | +0.008 | [+0.000, +0.025] |
| ember-sonnet | sonnet55 | all-defect recall | 10 | +0.013 | [+0.000, +0.025] |
| ember-sonnet | sonnet55 | precision | 10 | -0.007 | [-0.017, +0.000] |
| ember-sonnet | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| ember-sonnet | sonnet55 | false block | 2 | +0.167 | [+0.000, +0.333] |
| ember-sonnet | sonnet55 | tokens | 12 | +21564.722 | [+19117.694, +24009.472] |
| ember-sonnet | sonnet55 | seconds, seats in parallel (derived) | 12 | -15.312 | [-45.738, +10.243] |
| ember-sonnet | sonnet55 | seconds, seats summed | 12 | +33.965 | [+4.951, +60.514] |
| ember-sonnet | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-luna-luna | sonnet55 | blocking recall | 9 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet55 | all-defect recall | 9 | +0.009 | [-0.019, +0.042] |
| haiku-luna-luna | sonnet55 | precision | 9 | -0.061 | [-0.092, -0.033] |
| haiku-luna-luna | sonnet55 | false pass | 9 | +0.000 | [+0.000, +0.000] |
| haiku-luna-luna | sonnet55 | false block | 2 | +0.250 | [+0.000, +0.500] |
| haiku-luna-luna | sonnet55 | tokens | 11 | +38865.424 | [+35042.348, +43038.333] |
| haiku-luna-luna | sonnet55 | seconds, seats in parallel (derived) | 11 | +66.425 | [+38.643, +101.793] |
| haiku-luna-luna | sonnet55 | seconds, seats summed | 11 | +163.675 | [+134.380, +201.443] |
| haiku-luna-luna | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| ember-luna-luna | sonnet55 | blocking recall | 10 | +0.008 | [+0.000, +0.025] |
| ember-luna-luna | sonnet55 | all-defect recall | 10 | -0.004 | [-0.033, +0.017] |
| ember-luna-luna | sonnet55 | precision | 10 | -0.022 | [-0.038, -0.008] |
| ember-luna-luna | sonnet55 | false pass | 10 | +0.000 | [+0.000, +0.000] |
| ember-luna-luna | sonnet55 | false block | 2 | +0.333 | [+0.000, +0.667] |
| ember-luna-luna | sonnet55 | tokens | 12 | +19805.361 | [+17348.972, +22482.083] |
| ember-luna-luna | sonnet55 | seconds, seats in parallel (derived) | 12 | -19.652 | [-50.492, +9.077] |
| ember-luna-luna | sonnet55 | seconds, seats summed | 12 | +70.930 | [+44.138, +97.963] |
| ember-luna-luna | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |
| haiku-qwen | sonnet55 | blocking recall | 9 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet55 | all-defect recall | 9 | +0.014 | [-0.009, +0.046] |
| haiku-qwen | sonnet55 | precision | 9 | -0.059 | [-0.105, -0.020] |
| haiku-qwen | sonnet55 | false pass | 9 | +0.000 | [+0.000, +0.000] |
| haiku-qwen | sonnet55 | false block | 2 | +0.500 | [+0.000, +1.000] |
| haiku-qwen | sonnet55 | tokens | 11 | +41589.924 | [+34271.833, +50025.727] |
| haiku-qwen | sonnet55 | seconds, seats in parallel (derived) | 11 | +94.303 | [+47.596, +146.003] |
| haiku-qwen | sonnet55 | seconds, seats summed | 11 | +207.894 | [+145.776, +278.228] |
| haiku-qwen | sonnet55 | cost (USD, client estimate) | - | not recorded | not recorded |

## Blocking recall tests

| arm | baseline | cases | cases won / lost | sign test p | p after Holm correction | detectable change (unadjusted normal approximation) | smallest two-sided sign-test p at this case count | first Holm threshold | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet55 | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0042 | not resolved |
| haiku | sonnet | 9 | 0 / 3 | 0.2500 | 1.0000 | 0.047 | 0.0039 | 0.0042 | not resolved |
| sol | sonnet | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0042 | not resolved |
| terra | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.047 | 0.0020 | 0.0042 | not resolved |
| luna | sonnet | 10 | 0 / 9 | 0.0039 | 0.0469 | 0.144 | 0.0020 | 0.0042 | worse |
| ember | sonnet | 10 | 0 / 2 | 0.5000 | 1.0000 | 0.031 | 0.0020 | 0.0042 | not resolved |
| wonder | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0042 | not resolved |
| qwen | sonnet | 10 | 0 / 3 | 0.2500 | 1.0000 | 0.052 | 0.0020 | 0.0042 | not resolved |
| grok | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.047 | 0.0020 | 0.0042 | not resolved |
| wonder-sol-ember | sonnet | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0042 | not resolved |
| haiku-luna-luna | sonnet | 9 | 0 / 1 | 1.0000 | 1.0000 | 0.026 | 0.0039 | 0.0042 | not resolved |
| ember-luna-luna | sonnet | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0042 | not resolved |
| haiku-qwen | sonnet | 9 | 0 / 1 | 1.0000 | 1.0000 | 0.026 | 0.0039 | 0.0042 | not resolved |
| sonnet | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| haiku | sonnet55 | 9 | 0 / 2 | 0.5000 | 1.0000 | 0.044 | 0.0039 | 0.0038 | not resolved |
| sol | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| terra | sonnet55 | 10 | 1 / 1 | 1.0000 | 1.0000 | 0.054 | 0.0020 | 0.0038 | not resolved |
| luna | sonnet55 | 10 | 0 / 8 | 0.0078 | 0.1016 | 0.151 | 0.0020 | 0.0038 | not resolved |
| ember | sonnet55 | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| wonder | sonnet55 | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0038 | not resolved |
| qwen | sonnet55 | 10 | 0 / 3 | 0.2500 | 1.0000 | 0.036 | 0.0020 | 0.0038 | not resolved |
| grok | sonnet55 | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| wonder-sol-ember | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| ember-sonnet | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| haiku-luna-luna | sonnet55 | 9 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0039 | 0.0038 | not resolved |
| ember-luna-luna | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| haiku-qwen | sonnet55 | 9 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0039 | 0.0038 | not resolved |

## Per case

| arm | case | valid runs of attempted | blocking recall | all-defect recall | precision | false pass | false block | tokens | seconds, seats in parallel (derived) | seconds, seats summed | cost (USD, client estimate) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet | S1 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 19460 | 65.5 | 65.5 | 0.1225 |
| sonnet | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18317 | 56.1 | 56.1 | 0.1108 |
| sonnet | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 15622 | 44.8 | 44.8 | 0.0917 |
| sonnet | S4 | 3 of 3 | 1.000 | 0.917 | 1.000 | 0.000 | not applicable | 16099 | 46.6 | 46.6 | 0.0943 |
| sonnet | S5 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 18805 | 60.9 | 60.9 | 0.1191 |
| sonnet | T1 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 20409 | 68.9 | 68.9 | 0.1312 |
| sonnet | T2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 21168 | 68.8 | 68.8 | 0.1353 |
| sonnet | T3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 22874 | 170.1 | 170.1 | 0.1315 |
| sonnet | T4 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 19773 | 63.1 | 63.1 | 0.1221 |
| sonnet | T5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 19022 | 62.7 | 62.7 | 0.1188 |
| sonnet | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 17452 | 50.9 | 50.9 | 0.0980 |
| sonnet | T6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 17929 | 53.1 | 53.1 | 0.1014 |
| sonnet55 | S1 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18103 | 62.8 | 62.8 | 0.1114 |
| sonnet55 | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18306 | 61.4 | 61.4 | 0.1132 |
| sonnet55 | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 17270 | 61.4 | 61.4 | 0.1107 |
| sonnet55 | S4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 18312 | 65.7 | 65.7 | 0.1190 |
| sonnet55 | S5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18353 | 64.5 | 64.5 | 0.1171 |
| sonnet55 | T1 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 20855 | 79.5 | 79.5 | 0.1382 |
| sonnet55 | T2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 24568 | 100.4 | 100.4 | 0.1719 |
| sonnet55 | T3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 21669 | 89.4 | 89.4 | 0.1508 |
| sonnet55 | T4 | 3 of 3 | 0.917 | 0.958 | 1.000 | 0.000 | not applicable | 18585 | 63.4 | 63.4 | 0.1127 |
| sonnet55 | T5 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 29037 | 219.9 | 219.9 | 0.1929 |
| sonnet55 | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 24920 | 105.9 | 105.9 | 0.1752 |
| sonnet55 | T6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 28450 | 131.2 | 131.2 | 0.2091 |
| haiku | S1 | 3 of 3 | 1.000 | 0.958 | 0.958 | 0.000 | not applicable | 36397 | 104.8 | 104.8 | 0.0145 |
| haiku | S2 | 1 of 3 | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs |
| haiku | S3 | 3 of 3 | 0.917 | 0.917 | 1.000 | 0.000 | not applicable | 29014 | 79.9 | 79.9 | 0.0112 |
| haiku | S4 | 3 of 3 | 1.000 | 1.000 | 0.958 | 0.000 | not applicable | 38283 | 115.0 | 115.0 | 0.0157 |
| haiku | S5 | 3 of 3 | 1.000 | 1.000 | 0.826 | 0.000 | not applicable | 34789 | 100.2 | 100.2 | 0.0138 |
| haiku | T1 | 3 of 3 | 1.000 | 1.000 | 0.963 | 0.000 | not applicable | 43580 | 131.2 | 131.2 | 0.0180 |
| haiku | T2 | 3 of 3 | 1.000 | 1.000 | 0.958 | 0.000 | not applicable | 40706 | 118.3 | 118.3 | 0.0164 |
| haiku | T3 | 2 of 3 | 0.875 | 0.938 | 1.000 | 0.000 | not applicable | 47910 | 155.7 | 155.7 | 0.0206 |
| haiku | T4 | 3 of 3 | 0.917 | 0.958 | 0.911 | 0.000 | not applicable | 41138 | 120.4 | 120.4 | 0.0167 |
| haiku | T5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 49226 | 246.2 | 246.2 | 0.0194 |
| haiku | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 52940 | 173.4 | 173.4 | 0.0225 |
| haiku | T6 | 2 of 3 | not applicable | not applicable | 0.500 | not applicable | 0.500 | 64957 | 346.7 | 346.7 | 0.0255 |
| sol | S1 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 20717 | 268.2 | 268.2 | not recorded |
| sol | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 9534 | 77.2 | 77.2 | not recorded |
| sol | S3 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 8677 | 69.5 | 69.5 | not recorded |
| sol | S4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 9423 | 82.9 | 82.9 | not recorded |
| sol | S5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 10420 | 96.8 | 96.8 | not recorded |
| sol | T1 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 11581 | 113.8 | 113.8 | not recorded |
| sol | T2 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 11977 | 118.7 | 118.7 | not recorded |
| sol | T3 | 3 of 3 | 1.000 | 1.000 | 0.970 | 0.000 | not applicable | 12721 | 141.9 | 141.9 | not recorded |
| sol | T4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 10633 | 91.1 | 91.1 | not recorded |
| sol | T5 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 12228 | 187.8 | 187.8 | not recorded |
| sol | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 7607 | 25.7 | 25.7 | not recorded |
| sol | T6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 8887 | 60.5 | 60.5 | not recorded |
| terra | S1 | 3 of 3 | 1.000 | 0.917 | 0.839 | 0.000 | not applicable | 7582 | 33.7 | 33.7 | not recorded |
| terra | S2 | 3 of 3 | 1.000 | 1.000 | 0.939 | 0.000 | not applicable | 7449 | 31.2 | 31.2 | not recorded |
| terra | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 6687 | 26.9 | 26.9 | not recorded |
| terra | S4 | 3 of 3 | 1.000 | 0.875 | 0.944 | 0.000 | not applicable | 6936 | 29.5 | 29.5 | not recorded |
| terra | S5 | 3 of 3 | 1.000 | 1.000 | 0.967 | 0.000 | not applicable | 7480 | 34.0 | 34.0 | not recorded |
| terra | T1 | 3 of 3 | 1.000 | 0.958 | 0.926 | 0.000 | not applicable | 7647 | 31.5 | 31.5 | not recorded |
| terra | T2 | 3 of 3 | 1.000 | 0.875 | 0.876 | 0.000 | not applicable | 8020 | 35.3 | 35.3 | not recorded |
| terra | T3 | 3 of 3 | 0.833 | 0.875 | 0.896 | 0.000 | not applicable | 7471 | 33.5 | 33.5 | not recorded |
| terra | T4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 7615 | 27.3 | 27.3 | not recorded |
| terra | T5 | 3 of 3 | 1.000 | 1.000 | 0.922 | 0.000 | not applicable | 7409 | 31.6 | 31.6 | not recorded |
| terra | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 6963 | 9.4 | 9.4 | not recorded |
| terra | T6 | 3 of 3 | not applicable | not applicable | 1.000 | not applicable | 0.000 | 7526 | 22.1 | 22.1 | not recorded |
| luna | S1 | 3 of 3 | 0.833 | 0.792 | 1.000 | 0.000 | not applicable | 10710 | 148.1 | 148.1 | not recorded |
| luna | S2 | 3 of 3 | 0.917 | 0.750 | 1.000 | 0.000 | not applicable | 8144 | 43.6 | 43.6 | not recorded |
| luna | S3 | 3 of 3 | 1.000 | 0.750 | 1.000 | 0.000 | not applicable | 8012 | 50.3 | 50.3 | not recorded |
| luna | S4 | 3 of 3 | 0.917 | 0.625 | 1.000 | 0.000 | not applicable | 8236 | 53.1 | 53.1 | not recorded |
| luna | S5 | 3 of 3 | 0.833 | 0.750 | 1.000 | 0.000 | not applicable | 8131 | 45.6 | 45.6 | not recorded |
| luna | T1 | 3 of 3 | 0.917 | 0.708 | 0.933 | 0.000 | not applicable | 8590 | 48.3 | 48.3 | not recorded |
| luna | T2 | 3 of 3 | 0.583 | 0.667 | 0.944 | 0.000 | not applicable | 8865 | 50.4 | 50.4 | not recorded |
| luna | T3 | 3 of 3 | 0.583 | 0.750 | 1.000 | 0.000 | not applicable | 8045 | 43.0 | 43.0 | not recorded |
| luna | T4 | 3 of 3 | 0.917 | 0.708 | 1.000 | 0.000 | not applicable | 8599 | 45.6 | 45.6 | not recorded |
| luna | T5 | 3 of 3 | 0.583 | 0.583 | 1.000 | 0.000 | not applicable | 8750 | 56.6 | 56.6 | not recorded |
| luna | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 8400 | 35.1 | 35.1 | not recorded |
| luna | T6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 9186 | 51.3 | 51.3 | not recorded |
| ember | S1 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 21780 | 49.2 | 49.2 | not recorded |
| ember | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18646 | 38.4 | 38.4 | not recorded |
| ember | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 20160 | 45.9 | 45.9 | not recorded |
| ember | S4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 18255 | 39.6 | 39.6 | not recorded |
| ember | S5 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 16277 | 29.7 | 29.7 | not recorded |
| ember | T1 | 3 of 3 | 1.000 | 1.000 | 0.967 | 0.000 | not applicable | 23706 | 54.8 | 54.8 | not recorded |
| ember | T2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 25516 | 60.3 | 60.3 | not recorded |
| ember | T3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 24770 | 59.0 | 59.0 | not recorded |
| ember | T4 | 3 of 3 | 0.917 | 0.958 | 1.000 | 0.000 | not applicable | 24270 | 57.8 | 57.8 | not recorded |
| ember | T5 | 3 of 3 | 0.917 | 0.958 | 0.958 | 0.000 | not applicable | 25220 | 69.5 | 69.5 | not recorded |
| ember | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 31648 | 81.3 | 81.3 | not recorded |
| ember | T6 | 3 of 3 | not applicable | not applicable | 0.000 | not applicable | 0.333 | 40028 | 116.4 | 116.4 | not recorded |
| wonder | S1 | 3 of 3 | 1.000 | 0.875 | 0.958 | 0.000 | not applicable | 15973 | 40.2 | 40.2 | not recorded |
| wonder | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 14519 | 59.8 | 59.8 | not recorded |
| wonder | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 17288 | 57.2 | 57.2 | not recorded |
| wonder | S4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 14621 | 39.3 | 39.3 | not recorded |
| wonder | S5 | 3 of 3 | 1.000 | 1.000 | 0.963 | 0.000 | not applicable | 15460 | 38.8 | 38.8 | not recorded |
| wonder | T1 | 3 of 3 | 1.000 | 1.000 | 0.963 | 0.000 | not applicable | 20419 | 59.1 | 59.1 | not recorded |
| wonder | T2 | 3 of 3 | 1.000 | 1.000 | 0.892 | 0.000 | not applicable | 18900 | 83.2 | 83.2 | not recorded |
| wonder | T3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 17396 | 67.1 | 67.1 | not recorded |
| wonder | T4 | 3 of 3 | 0.917 | 0.958 | 0.958 | 0.000 | not applicable | 18601 | 79.2 | 79.2 | not recorded |
| wonder | T5 | 3 of 3 | 1.000 | 0.958 | 0.958 | 0.000 | not applicable | 20812 | 94.8 | 94.8 | not recorded |
| wonder | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 30709 | 114.1 | 114.1 | not recorded |
| wonder | T6 | 3 of 3 | not applicable | not applicable | 0.000 | not applicable | 1.000 | 38093 | 271.2 | 271.2 | not recorded |
| qwen | S1 | 3 of 3 | 1.000 | 0.917 | 1.000 | 0.000 | not applicable | 15752 | 98.7 | 98.7 | not recorded |
| qwen | S2 | 2 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 13906 | 81.1 | 81.1 | not recorded |
| qwen | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 13024 | 82.6 | 82.6 | not recorded |
| qwen | S4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 13338 | 83.4 | 83.4 | not recorded |
| qwen | S5 | 3 of 3 | 1.000 | 1.000 | 0.963 | 0.000 | not applicable | 14841 | 91.5 | 91.5 | not recorded |
| qwen | T1 | 3 of 3 | 0.917 | 0.875 | 0.958 | 0.000 | not applicable | 17547 | 115.2 | 115.2 | not recorded |
| qwen | T2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 16452 | 104.2 | 104.2 | not recorded |
| qwen | T3 | 3 of 3 | 0.917 | 0.958 | 1.000 | 0.000 | not applicable | 21084 | 228.2 | 228.2 | not recorded |
| qwen | T4 | 3 of 3 | 0.833 | 0.833 | 0.861 | 0.000 | not applicable | 16079 | 100.8 | 100.8 | not recorded |
| qwen | T5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 18510 | 144.4 | 144.4 | not recorded |
| qwen | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 42155 | 331.9 | 331.9 | not recorded |
| qwen | T6 | 3 of 3 | not applicable | not applicable | 0.500 | not applicable | 0.333 | 30058 | 228.1 | 228.1 | not recorded |
| grok | S1 | 3 of 3 | 1.000 | 0.875 | 0.926 | 0.000 | not applicable | not recorded | 851.6 | 851.6 | not recorded |
| grok | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 47991 | 406.1 | 406.1 | not recorded |
| grok | S3 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 51079 | 502.8 | 502.8 | not recorded |
| grok | S4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 48355 | 490.4 | 490.4 | not recorded |
| grok | S5 | 3 of 3 | 1.000 | 1.000 | 0.902 | 0.000 | not applicable | 53501 | 540.3 | 540.3 | not recorded |
| grok | T1 | 3 of 3 | 1.000 | 0.833 | 1.000 | 0.000 | not applicable | not recorded | 686.3 | 686.3 | not recorded |
| grok | T2 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 59580 | 567.4 | 567.4 | not recorded |
| grok | T3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | not recorded | 789.6 | 789.6 | not recorded |
| grok | T4 | 3 of 3 | 0.833 | 0.833 | 0.952 | 0.000 | not applicable | 54124 | 526.9 | 526.9 | not recorded |
| grok | T5 | 3 of 3 | 1.000 | 0.958 | 0.944 | 0.000 | not applicable | 56255 | 545.6 | 545.6 | not recorded |
| grok | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | not recorded | 1096.3 | 1096.3 | not recorded |
| grok | T6 | 0 of 3 | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs |
| wonder-sol-ember | S1 | 3 of 3 | 1.000 | 0.875 | 0.970 | 0.000 | not applicable | 58469 | 268.2 | 357.6 | not recorded |
| wonder-sol-ember | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 42700 | 77.2 | 175.4 | not recorded |
| wonder-sol-ember | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 46125 | 69.5 | 172.6 | not recorded |
| wonder-sol-ember | S4 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 42299 | 82.9 | 161.8 | not recorded |
| wonder-sol-ember | S5 | 3 of 3 | 1.000 | 1.000 | 0.967 | 0.000 | not applicable | 42157 | 96.8 | 165.3 | not recorded |
| wonder-sol-ember | T1 | 3 of 3 | 1.000 | 1.000 | 0.939 | 0.000 | not applicable | 55705 | 113.8 | 227.7 | not recorded |
| wonder-sol-ember | T2 | 3 of 3 | 1.000 | 1.000 | 0.914 | 0.000 | not applicable | 56393 | 121.6 | 262.1 | not recorded |
| wonder-sol-ember | T3 | 3 of 3 | 1.000 | 1.000 | 0.978 | 0.000 | not applicable | 54887 | 141.9 | 268.0 | not recorded |
| wonder-sol-ember | T4 | 3 of 3 | 1.000 | 1.000 | 0.963 | 0.000 | not applicable | 53504 | 93.5 | 228.1 | not recorded |
| wonder-sol-ember | T5 | 3 of 3 | 1.000 | 1.000 | 0.926 | 0.000 | not applicable | 58261 | 194.6 | 352.1 | not recorded |
| wonder-sol-ember | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 69965 | 125.4 | 221.1 | not recorded |
| wonder-sol-ember | T6 | 3 of 3 | not applicable | not applicable | 0.000 | not applicable | 1.000 | 87008 | 271.2 | 448.2 | not recorded |
| ember-sonnet | S1 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 41240 | 66.0 | 114.7 | not recorded |
| ember-sonnet | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 36963 | 56.1 | 94.5 | not recorded |
| ember-sonnet | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 35782 | 47.4 | 90.7 | not recorded |
| ember-sonnet | S4 | 3 of 3 | 1.000 | 0.917 | 1.000 | 0.000 | not applicable | 34354 | 47.0 | 86.2 | not recorded |
| ember-sonnet | S5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 35082 | 60.9 | 90.5 | not recorded |
| ember-sonnet | T1 | 3 of 3 | 1.000 | 1.000 | 0.967 | 0.000 | not applicable | 44115 | 68.9 | 123.7 | not recorded |
| ember-sonnet | T2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 46685 | 69.1 | 129.1 | not recorded |
| ember-sonnet | T3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 47643 | 170.1 | 229.2 | not recorded |
| ember-sonnet | T4 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 44044 | 67.8 | 120.8 | not recorded |
| ember-sonnet | T5 | 3 of 3 | 1.000 | 1.000 | 0.967 | 0.000 | not applicable | 44242 | 70.7 | 132.2 | not recorded |
| ember-sonnet | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 49100 | 81.5 | 132.1 | not recorded |
| ember-sonnet | T6 | 3 of 3 | not applicable | not applicable | 0.000 | not applicable | 0.333 | 57957 | 116.4 | 169.5 | not recorded |
| haiku-luna-luna | S1 | 3 of 3 | 1.000 | 0.958 | 0.958 | 0.000 | not applicable | 55581 | 187.8 | 301.9 | not recorded |
| haiku-luna-luna | S2 | 1 of 3 | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs |
| haiku-luna-luna | S3 | 3 of 3 | 1.000 | 0.958 | 1.000 | 0.000 | not applicable | 45080 | 79.9 | 181.2 | not recorded |
| haiku-luna-luna | S4 | 3 of 3 | 1.000 | 1.000 | 0.926 | 0.000 | not applicable | 54456 | 115.0 | 215.5 | not recorded |
| haiku-luna-luna | S5 | 3 of 3 | 1.000 | 1.000 | 0.842 | 0.000 | not applicable | 50452 | 100.2 | 180.8 | not recorded |
| haiku-luna-luna | T1 | 3 of 3 | 1.000 | 1.000 | 0.930 | 0.000 | not applicable | 60767 | 131.2 | 228.0 | not recorded |
| haiku-luna-luna | T2 | 3 of 3 | 1.000 | 1.000 | 0.933 | 0.000 | not applicable | 58647 | 118.3 | 222.8 | not recorded |
| haiku-luna-luna | T3 | 2 of 3 | 1.000 | 1.000 | 0.950 | 0.000 | not applicable | 64360 | 155.7 | 248.2 | not recorded |
| haiku-luna-luna | T4 | 3 of 3 | 0.917 | 0.958 | 0.911 | 0.000 | not applicable | 58541 | 120.4 | 214.6 | not recorded |
| haiku-luna-luna | T5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 66799 | 246.2 | 359.8 | not recorded |
| haiku-luna-luna | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 69536 | 173.4 | 240.2 | not recorded |
| haiku-luna-luna | T6 | 2 of 3 | not applicable | not applicable | 0.500 | not applicable | 0.500 | 83426 | 346.7 | 451.5 | not recorded |
| ember-luna-luna | S1 | 3 of 3 | 1.000 | 0.875 | 1.000 | 0.000 | not applicable | 40964 | 159.5 | 246.3 | not recorded |
| ember-luna-luna | S2 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 34913 | 46.0 | 125.1 | not recorded |
| ember-luna-luna | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 36227 | 52.9 | 147.1 | not recorded |
| ember-luna-luna | S4 | 3 of 3 | 1.000 | 0.875 | 0.958 | 0.000 | not applicable | 34428 | 53.1 | 140.2 | not recorded |
| ember-luna-luna | S5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 31940 | 45.6 | 110.2 | not recorded |
| ember-luna-luna | T1 | 3 of 3 | 1.000 | 1.000 | 0.930 | 0.000 | not applicable | 40892 | 57.7 | 151.7 | not recorded |
| ember-luna-luna | T2 | 3 of 3 | 1.000 | 1.000 | 0.958 | 0.000 | not applicable | 43457 | 62.1 | 164.8 | not recorded |
| ember-luna-luna | T3 | 3 of 3 | 1.000 | 1.000 | 0.972 | 0.000 | not applicable | 41442 | 61.3 | 155.7 | not recorded |
| ember-luna-luna | T4 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 41673 | 62.1 | 151.9 | not recorded |
| ember-luna-luna | T5 | 3 of 3 | 1.000 | 1.000 | 0.963 | 0.000 | not applicable | 42793 | 71.9 | 183.1 | not recorded |
| ember-luna-luna | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 48244 | 81.3 | 148.1 | not recorded |
| ember-luna-luna | T6 | 3 of 3 | not applicable | not applicable | 0.000 | not applicable | 0.667 | 59122 | 116.4 | 232.4 | not recorded |
| haiku-qwen | S1 | 3 of 3 | 1.000 | 0.958 | 0.958 | 0.000 | not applicable | 52148 | 108.8 | 203.5 | not recorded |
| haiku-qwen | S2 | 1 of 3 | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs | too few valid runs |
| haiku-qwen | S3 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 42038 | 83.6 | 162.5 | not recorded |
| haiku-qwen | S4 | 3 of 3 | 1.000 | 1.000 | 0.958 | 0.000 | not applicable | 51621 | 115.0 | 198.4 | not recorded |
| haiku-qwen | S5 | 3 of 3 | 1.000 | 1.000 | 0.826 | 0.000 | not applicable | 49630 | 109.5 | 191.7 | not recorded |
| haiku-qwen | T1 | 3 of 3 | 1.000 | 1.000 | 0.939 | 0.000 | not applicable | 61127 | 136.9 | 246.4 | not recorded |
| haiku-qwen | T2 | 3 of 3 | 1.000 | 1.000 | 0.963 | 0.000 | not applicable | 57158 | 122.2 | 222.5 | not recorded |
| haiku-qwen | T3 | 2 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 71788 | 329.6 | 452.6 | not recorded |
| haiku-qwen | T4 | 3 of 3 | 0.917 | 0.958 | 0.826 | 0.000 | not applicable | 57217 | 122.7 | 221.3 | not recorded |
| haiku-qwen | T5 | 3 of 3 | 1.000 | 1.000 | 1.000 | 0.000 | not applicable | 67736 | 269.2 | 390.6 | not recorded |
| haiku-qwen | S6 | 3 of 3 | not applicable | not applicable | not applicable | not applicable | 0.000 | 95096 | 331.9 | 505.3 | not recorded |
| haiku-qwen | T6 | 2 of 3 | not applicable | not applicable | 0.500 | not applicable | 1.000 | 92054 | 352.2 | 536.3 | not recorded |

## Limits

- A join of seat findings is not the full `/sc:spec-panel` or `/sc:reflect` pipeline: those add ledgers and debate, and `review caller-eval` measures them.
- Arms that share a model are not independent of each other.
- A wrong finding that two seats both report counts twice against precision, unless it matches a key item.
- No repeated-Sonnet control was run, because the seating rule does not allow Sonnet twice, so no combination's gain is separated from the gain of extra calls.
- The answer keys are model-written.
- Cost is a client-side estimate from Claude Code, not a bill; it reads `not recorded` when a call has no list or managed price.
