c16c9f58e1a2434e0b8efe342f0eaf028e43fd9f

family: stale-tier3-draw
defect: a sentence about what a seat can draw that ignores the Tier 3 stand-ins and the no-repeat rule
search: grep -n -e "distinct_across_slots" -e "beyond" -e "can draw" -e "draws" docs/reference/review-panel-live7.md
before:
  docs/reference/review-panel-live7.md:13 (tier4, two draws differ: still true)
  docs/reference/review-panel-live7.md:65 (the stale sentence)
coupled: none
after: line 65 now names Terra only and points at the seat rules; line 13 unchanged
