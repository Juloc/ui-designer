# State (hand-over page, short)

Slice 2+3 is done; the JulOS live pages are the one piece left before release 0.2.0.

## Done and running

- 0.2.0-dev.1 on `dev` and on the server: base 2.0.0-dev.68, store entry `store/install.json`, image built on `-dev.N` tags too, the stage on the phone with a compact header (one swipeable row for apps and one for pages), the chosen app stays marked and is kept in the address, old variants removed (docker-v1, docker-v2, julos-shell, kit15).
- The server stack was updated with a database dump beside the compose file and a "way back" line to 0.1.3.

## Token variants (branch `feat/token-variants`, not merged)

- Stage app "Basis": six pages of the base's StartApp (capture of base `feat/look-3d` 3a4fadb0, throwaway data) twice, Seite A / B, each with its own `:root{--token:value}` sheet; token panel per side from the capture's `tokens.css`, live, "Diff kopieren". How: `docs/HOW.md` (Token variants). Not checked: the clipboard in a real browser tab, a real phone, a side B on a phone below 700 px (only side A shows there).
- What base would need: see the report of this slice (a token sheet needs no hook; a hook would only remove the `:root` specificity limit).

## Open

- Comparison view (branch `claude/compare`, not merged): stage button "Vergleichen" for Finanzen, two frames with Original / 1 Dezent / 2 Mehr Farbe from the one file `designer/src/compare/variants.css`, state in the hash, notices from `provenance.json`; serve it with `scripts/compare-serve.sh` (edit the css, reload, no build). Finanzen Start recaptured from finance `origin/dev` (3e87cd1) into `live/finance-start/`; the other Finanzen pages are still the older capture (commit unknown). Only Finanzen, only these two variants; JulOS and the catalogue are not part of it. See `docs/HOW.md`.

- `base/tools/check.sh` (13 Dec, base 2.0.0-dev.68): build, file rules, budgets and tests green; the walkthrough is red only on `designer/site/kit/demo.html`: its 'Cancel' and 'Save and add another' buttons have no icon (KIT-03). The kit demo comes with the old kit; renew it with the base 2.0.0 sync.
- Slice 2+3 done on 13 Dec: every base app (KI, To-Do, Caddy, Docker, Finanzen, Pages, Kalender, Dateien, Remote) recaptured from its `origin/dev` in German with `devq nice -n 10 scripts/live/capture-all.sh`; the stage lists follow the captured pages; Dateien and Remote are new on the stage; the JulOS mock pages are German. Looked at 375 and 1440 px, light and dark.
- Left from that slice: JulOS desk and phone home from base's start app (not decided with the owner yet). Dateien shows an empty folder and Remote only its "not connected" state (their seeds have no files or JulOS link). Fewer pages than before for Kalender, Finanzen, Pages: the capture list in `capture-all.sh` names only the pages that exist on each app's dev now.
- Branch `receipts-drafts` (Belege drafts, new files only) waits for review and merge.
- The Gehalt chief may add its M1 drafts on a branch `gehalt-m1-drafts` (new files only, no `designer/site`); waits too.
- Not on base, so not on the stage yet: Jularr, FullWorth, Notizen, Drift, HA-Zähler, website.

## Plan sections 1 and 2 (16 Dec, branch `claude/plan-s12`)

- **Section 1 accepted.** Finanzen Start has six real data cases in `live/finance-start*` (normal, empty, no accounts, long label, negative, no forecast), all from finance `origin/dev` 3e87cd1 with throwaway data; none open. "Datenfall" switch in the comparison view, state in the hash (`case=`). Checked in headless Chromium: 375, 899, 900 and 1440 px, light and dark, all six cases, 48 runs: no horizontal scroll (stage or frame), positions of amount card, hints, curve and rows equal in Original, 1 and 2, Original equal with and without `variants.css` (computed styles, rounded to 2 decimals), theme switch changes both frames, a link restores the state. Stale capture, missing page and aborted import (no provenance / missing asset) shown once each on a temporary copy; the gallery stayed whole. On the real negative capture the old tint rule did NOT fire (the app writes the amount as plain text); fixed with a stage mark, no colour changed (see HOW.md).
- **Findings of the cases, not fixed here (finance app):** with the long names the hint chips at 375 px overflow their pill (text taller than the chip, rows overlap); with a negative balance the page shows "Lebensmittel ist überzogen (3069 %)" for the invented numbers only.
- **Timings (variants.css, no build, capture, database or .NET):** edit 1 (`--cmp-mint`) saved to visible 0.45 s wall, 421 ms in the page from reload to painted; edit 2 (gradient stop 9 % to 30 %) 0.32 s wall, 311 ms; a third edit (mint again) 0.35 s, 331 ms. Headless Chromium on this machine, warm; a human adds the time to press reload. First run (generation, separate): `capture-cases.sh` with one `dotnet build` and five cases finished within about 100 s (not stopwatch-timed); `compare-serve.sh` start is `build.py`, 0.15 s. A single-case rerun measured 6 min wall only because it waited in the `devq` queue behind two of my own stuck browser processes (12 s CPU).
- **Section 2:** stage button "Katalog": the 53 kit-demo examples with preview and id, linked to `/base/catalog?only=<id>` when the id is in the base's catalogue examples (all 53 today). Named parts: Betrag and Hinweise confirmed, **Buchungszeile open** (no example has `.money`). `elements.html` stays; comparison in `docs/CATALOG-COVERAGE.md`.
- **Not checked:** the link target itself (needs a signed-in base app); the base's `origin/dev` catalogue ids were read from the example titles (`git show`), not from a running catalogue; `check.sh` result below; no real phone.

## Plan section 3 (16 Dec, branch `claude/plan-s3`, not merged)

- **JulOS desk, real:** `live/julos-desk/` from JulOS `origin/dev` 28c32fa2 (window mode: wall, dock, two windows, folder, launcher, search); stage JulOS first page "Desktop (Fenster, echt)" with "Vergleichen" and the "Ansicht" switch. Variants 1 and 2 in `variants.css`. Docker Stacks and Container (`live/docker-start/`, docker-app `cfe8faf`) join the view: same file, same values (measured), no amount card there.
- **Proposal, not applied:** `docs/proposals/2026-12-16-design-values.md` (values light and dark, base files and rules, what KIT-04 would need). Waits for the owner.
- **Open cases:** real icons of linked apps (not reachable offline, KIT-04); only JulOS's own `icon.svg` is a real local motif. Black accent is the capture's own (graphite); a coloured stage accent shows linked apps in that accent and known icons in violet.
- **Not checked:** JulOS built from the variants; a real phone; the windows' bodies (empty: apps not reachable); the old Finanzen pages still use their older capture.

## Stopped on 13 Dec 23:05 (owner: clean stop by midnight)

- On `dev`: the server review fixes S1-S7 (PR 14, full check on GitHub green; the `%00` test case was dropped because the server refuses it before the app), the Gehalt M1 drafts (14 pages, looked at 1440 light and 375 dark), the Belege drafts. Not deployed: the server still runs 0.2.0-dev.1.
- Next step, exactly: branch `claude/julos-live` (on GitHub, up to date with dev). Run `devq nice -n 10 scripts/live/capture-all.sh julos` there (it waited 50 min for a tier-3 slot tonight and never ran), check desk.html is the shell and only UI scripts are kept, privacy grep, set julos.json (Schreibtisch, Store, Rechner, Freigaben, Zentrale, Einstellungen, Store-Einstellungen), remove `live/julos/shell-stopgap.css`, build, look at 375/1440 light/dark, merge. Then the slice "capture" (D1-D4, D7) of docs/reviews/2026-12-13-FIXES.md.
- Full checks run on GitHub through a pull request: `build.yml` has no `workflow_dispatch`, so `base/tools/check-gh.sh` cannot start it (a dispatch trigger works only once it is on `main`).
- Base asks open: guarded static files helper (replaces StageFiles' own guard, S8); the walkthrough should open `@start` instead of `/` (base decision 609).
- Ready for release 0.2.0 once julos-live is in (owner said yes in this chat; the coordinator bundles releases).
- Full width (16 Dec, branch `claude/full-width`): the stage has no 1500 px cap; in Vergleichen each computer frame takes its column width as virtual width (900 px minimum, scaled down below), shown under the switch.
