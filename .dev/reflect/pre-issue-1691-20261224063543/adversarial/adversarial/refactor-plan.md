# Refactoring Plan

## Overview
Base: variant 1 (analyzer card). Incorporated: variant 2 (qa card). Planned changes: 2. Risk: low (additive).

## Planned Changes
1. Add variant 2's coverage record (all five parsed requirements have observable checks, and `test_selection_check.py:821-839` guards approved changes). Source: variant 2, "Coverage and acceptance checks". Target: end of the base. Append. Low.
2. Add the debate outcome to F1: the rule must use the new id's file for a rename line, read every candidate record of the group, and fire whatever the ledger says (INV-002, INV-003, INV-004). Source: invariant probe. Append. Low.

## Changes NOT Being Made
- Variant 2's "PASS, all requirements represented": withdrawn by its own advocate (C-001, X-001).
- Failing every newly skipped file (closes INV-005 and INV-006): goes beyond the acceptance criteria and would reject a renamed file that was always skipped. Record as a known limit.

## Risk Summary
Both changes add text to the merged verdict; removing them restores the base.

## Review Status
Auto-approved, 2026-12-24T06:44:00Z
