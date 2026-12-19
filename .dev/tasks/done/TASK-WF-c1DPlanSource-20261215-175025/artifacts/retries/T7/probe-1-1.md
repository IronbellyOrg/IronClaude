dd6ab5a05315536801eccd76fabbca078f5cec59
family s9-stop-contradiction
- defect form: the step table says S9 stops nothing while the code table lists S9 as a step of a stop code
- search: grep -n -F -e 'S9 finish' -e 'S6 to S9' -e 'S9 a note' -- docs/designs/sc-iteration-clickup.md .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md
- before: docs/designs/sc-iteration-clickup.md:493 (S9 finish, "none; `E-CLK-DUPLICATE-FOUND` is a finding"), :865 and :866 (steps "S0, S1, S6 to S9"), :864 (page cap, "in S9 a note only"); .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md:495, :867, :868, :866
- coupled sites: step table rows S6 to S8 (page 491 and 492, the lists of stop codes), row 819 (page cap in S9), the S9 sentence of SKILL.md:111 which already says a rate limit or a failed read at S9 is a stop
after (family s9-stop-contradiction): docs/designs/sc-iteration-clickup.md:493 and .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md:495 now name E-CLK-AUTH, E-CLK-RATE-LIMITED and E-CLK-READ as the stops of S9; :865, :866 and the copy's rows unchanged; no other line says S9 has no stop
