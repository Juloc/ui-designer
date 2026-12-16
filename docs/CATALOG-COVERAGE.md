# Kit demo examples against `elements.html` (16 Dec 2026)

The stage's "Katalog" page (`designer/src/catalog-links.json`, made by `build.py`) lists every example of the kit demo, found by `section[data-example]` in `designer/src/kit/demo.html` (53 on this day, Kit 2.0.0; the same 53 ids are in the base's `origin/dev` demo, 2.0.1-dev.61, and every id is the slug of a title in the base's catalogue examples, so `/base/catalog?only=<id>` exists for each).
`elements.html` (the stage's "Elemente" page, German, hand-written) has 14 sections. Matched by title and shared classes (a reading aid, not a test):

| elements.html | demo example(s) |
|---|---|
| Knöpfe | `buttons` |
| Kleine Knöpfe und Chips | `chips`, `filter-chips-with-counts`, `weekday-chips` |
| Tags | `notices-and-badges`, `state-tag` |
| Umschalter und Schalter | `choices` |
| Eingaben | `form-with-fields` |
| Liste in einer Karte | `rows-with-meters--links-and-tags`, `list-with-an-add-row-and-a-delete-row` |
| Werte zum Prüfen | `values-box-and-number-trio`, `values-box-and-quiet-line` |
| Fortschritt und Zahlen | `progress-and-numbers`, `hero-card-with-a-number-trio` |
| Diagramm (eine Reihe), Anteile, Verläufe | `bar-chart--donut-and-line-chart`, `small-bars` |
| Löschen | `list-with-an-add-row-and-a-delete-row` |
| Leiste unten (Handy) | `pill` |
| Ergebnis | `result-card`, `result-box` |

- Every section of `elements.html` has a counterpart in the demo. The other ~35 examples (card, empty state, dialog page, tables, week grid, dock and desktop parts, ...) exist only in the demo.
- What `elements.html` has that the demo does not: the German labels and its own made-up values; nothing else was found (not checked: pixel equality of the previews).
- **Not removed.** `elements.html` stays until the owner decides; the Katalog page shows the demo in English (the kit's own text), so removing it loses the German wording.
- Starter parts of Finanzen: Betrag (`hero-card-with-a-number-trio`) and Hinweise (`chips`) are confirmed (the example has all classes the real markup uses, the id is in the catalogue); **Buchungszeile is open**: no demo example has `.row .rn .rm .money` together (the demo has no `.money` at all), so nothing is linked for it.
