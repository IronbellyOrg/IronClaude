Status: incomplete
# Links, slice {{RF_PLACEHOLDER:m_slice}}

Run: {{RF_PLACEHOLDER:m_run}}
Issues in this slice: {{RF_PLACEHOLDER:m_count}}
Pairs in this slice: {{RF_PLACEHOLDER:m_pairs}}

One ISSUE block per issue, then one PAIR block per candidate pair. `prepare` fills the `m_` names itself; you fill every other marker with Edit and change nothing else.

<!-- issues-begin -->
## ISSUE {{RF_PLACEHOLDER:m_key}}
Title: {{RF_PLACEHOLDER:m_title}}
touches: {{RF_PLACEHOLDER:touches}}
<!-- issues-end -->

<!-- pairs-begin -->
## PAIR {{RF_PLACEHOLDER:m_pair}}
Issues: {{RF_PLACEHOLDER:m_a}} and {{RF_PLACEHOLDER:m_b}}
Signals: {{RF_PLACEHOLDER:m_signals}}
type: {{RF_PLACEHOLDER:type}}
evidence: {{RF_PLACEHOLDER:evidence}}
adjustment: {{RF_PLACEHOLDER:adjustment}}
recommended-answer: {{RF_PLACEHOLDER:recommended-answer}}
<!-- pairs-end -->

<!-- Status: complete is set by the checker verb after the file has been quiet, never by the worker. -->
