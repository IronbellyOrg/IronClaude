c16c9f58e1a2434e0b8efe342f0eaf028e43fd9f

family: names-count
defect: a document that states a number of tier-file entries that the file does not hold
search: grep -n -E -e "[0-9]+ entries" docs/reference/model-aliases.md docs/reference/review-panel-live7.md
before:
  docs/reference/model-aliases.md:27 "The 14 entries in its `names` map" (the map has 15)
  docs/reference/model-aliases.md:27 "has six gateway-tier alias entries" (the file has six tier aliases: true)
coupled: none
after: docs/reference/model-aliases.md:27 now says "The entries in its names map", with no number
