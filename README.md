# Guides for knowwhattobring.com

The site reads this folder once a day (about 3:23 am Central) and publishes new guides by itself. **Everything here is public.**

- `index.txt`: one guide name (slug) per line. A guide is only read if it is listed here.
- `guides/<slug>.json`: the guide, in English, French and Spanish.
- `held/<slug>.md`: drafts that were NOT confirmed. The site never reads these.
- `check.py`: run `python3 check.py` before every push. It must say OK.

## Guide format
`slug, cc, country (English name), region, city, category (English), url (official page), confirmed (true), checked_on (YYYY-MM-DD)`, then `en`, `fr`, `es`, each with:
`title, summary, bring [list], might [list], cost, cost_note, time, time_note, office, office_detail, office_note`.

Rules the site enforces: plain text (no `<`, `>`, `{`, `}`), the same number of lines in each language, the same numbers in `cost` in each language, `checked_on` at most 21 days old, 3 guides a day at most. Guides written by hand, edited or deleted in the site's Admin are never overwritten.
