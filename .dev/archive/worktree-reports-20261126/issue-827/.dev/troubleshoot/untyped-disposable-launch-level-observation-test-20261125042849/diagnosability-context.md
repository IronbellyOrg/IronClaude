# Diagnosability Context Card

**Wave**: 1.6 (abbreviated; no audit branches spawned)
**failing_component**: not localizable. The issue reports no failure, so S1.6.0 has no output "the failure asserts against". Scope file is a design doc, not a runtime component.
**diagnosability_verdict**: unknown
**issue_complexity**: trivial
**hard_stop**: false
**discriminator-required**: no (producers.md has 0 rows; no observed datum is missing from a failing run because there is no failing run)
**round**: 0/3 (no tasklist emitted, counter not incremented)

Reason for skipping the two audit branches: the protocol's own failure table maps "failing_component not localizable" to verdict `unknown`, continue to Wave 1.7 without hard-stop. Log-call and log-config inspection of a component that is not failing would produce no decision input.
