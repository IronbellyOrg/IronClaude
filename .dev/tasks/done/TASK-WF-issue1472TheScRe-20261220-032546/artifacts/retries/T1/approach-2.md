# Implementer claims
The pipeline uses existing stages and a first-match resume table. I checked pin status and existing requests before workflow runs to avoid a duplicate dispatch. This handles a completed run without a request but skips a failed manual run when its request remains open. No stage or helper changes.
