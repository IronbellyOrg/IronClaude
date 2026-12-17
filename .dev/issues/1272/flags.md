# Flags decision

- Decided by: user (taken as given)
- Depth: standard

| Field | Value | Reason |
|---|---|---|
| Mode | feature | The user requests a new required launch-context matrix and rules that carry it through the pipeline; retain the supplied mode. |
| Type | skill | The main change is to the brainstorm and workflow skill protocols; retain the supplied type despite supporting command and template changes. |
| Issue type | Feature | Feature mode outside the tests area maps to Feature. |
| Complexity | Medium | Follows standard depth (quick = Simple, standard = Medium, deep = Complex). |

## Validation

agrees. Type `skill` still fits: the central deliverable is a requirement carried between skills, with supporting changes to the design command, the MDTM task template and the repository PR template. This is a cross-surface feature, not merely a wording cleanup. The issue is filed with the user's `--mode feature --type skill` flags regardless; no flag differences are proposed.
