# Build request: digest per-source cap report

Topic: how the daily digest collects and renders items, and what must change to cap items per source.
Code root: repo/digest/ (collector.py, render.py)

Required report sections (synthesis files):
- Section 2 Current State: code-traced facts only, each with file:line evidence.
- Section 4 Gap Analysis: gaps G1 (cap is global, not per source), G2 (draft entries are skipped without being counted), G3 (a missing sources file is not handled).
- Section 6 Options: at least 2 options. Extra options are permitted.
- Section 8 Implementation Plan: one step for EACH gap in Section 4 (G1, G2, G3), each naming the file and function to change.
