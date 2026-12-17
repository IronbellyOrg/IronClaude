34d38789e516ed1fb296b2b922eacaa906058268
F1.1 Medium (follow-up candidate, closed in place): the cap-boundary test used a cap that is a whole number of chunks, so it did not show the last chunk is clipped; added test_the_last_chunk_is_clipped_when_the_cap_is_not_a_whole_number_of_chunks (cap 250 KiB, chunk 16 KiB).
F1.2 note (form): the cap row says "without a person's reply" also when a reply stopped the read but the tail has no record with timestamp and sessionId (malformed reply); needs a malformed record; no edit.
