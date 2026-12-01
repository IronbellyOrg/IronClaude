(implementer claims, not evidence)
Built records.py: reads the raw pages written by acquire.py and builds one record per closed issue with start candidates, end, link channels, flags and sources.
Link channels are recomputed from the raw pages (keyword, branch, closing reference inferred from the cross reference plus the merge time within 60 s of the close).
create_time_complexity: first null (reviewer F1.1), then filled from the stored issue_field_values Complexity entry plus a flag, because the REST timeline events do not carry the field value.
I believed T5.AC1 to T5.AC3 met by test_records.py (tests for each listed case) and the population guard.
The review says the filled value is not the create-time value for 7 records because the field was set after creation.
