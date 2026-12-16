# State (hand-over page, short)

Slice 2+3 is done; the JulOS live pages are the one piece left before release 0.2.0.

## Done and running

- 0.2.0-dev.1 on `dev` and on the server: base 2.0.0-dev.68, store entry `store/install.json`, image built on `-dev.N` tags too, the stage on the phone with a compact header (one swipeable row for apps and one for pages), the chosen app stays marked and is kept in the address, old variants removed (docker-v1, docker-v2, julos-shell, kit15).
- The server stack was updated with a database dump beside the compose file and a "way back" line to 0.1.3.

## Open

- Comparison view (branch `claude/compare`, not merged): stage button "Vergleichen" for Finanzen, two frames with Original / 1 Dezent / 2 Mehr Farbe from the one file `designer/src/compare/variants.css`, state in the hash, notices from `provenance.json`; serve it with `scripts/compare-serve.sh` (edit the css, reload, no build). Finanzen Start recaptured from finance `origin/dev` (3e87cd1) into `live/finance-start/`; the other Finanzen pages are still the older capture (commit unknown). Only Finanzen, only these two variants; JulOS and the catalogue are not part of it. See `docs/HOW.md`.

- `base/tools/check.sh` (13 Dec, base 2.0.0-dev.68): build, file rules, budgets and tests green; the walkthrough is red only on `designer/site/kit/demo.html`: its 'Cancel' and 'Save and add another' buttons have no icon (KIT-03). The kit demo comes with the old kit; renew it with the base 2.0.0 sync.
- Slice 2+3 done on 13 Dec: every base app (KI, To-Do, Caddy, Docker, Finanzen, Pages, Kalender, Dateien, Remote) recaptured from its `origin/dev` in German with `devq nice -n 10 scripts/live/capture-all.sh`; the stage lists follow the captured pages; Dateien and Remote are new on the stage; the JulOS mock pages are German. Looked at 375 and 1440 px, light and dark.
- Left from that slice: JulOS desk and phone home from base's start app (not decided with the owner yet). Dateien shows an empty folder and Remote only its "not connected" state (their seeds have no files or JulOS link). Fewer pages than before for Kalender, Finanzen, Pages: the capture list in `capture-all.sh` names only the pages that exist on each app's dev now.
- Branch `receipts-drafts` (Belege drafts, new files only) waits for review and merge.
- The Gehalt chief may add its M1 drafts on a branch `gehalt-m1-drafts` (new files only, no `designer/site`); waits too.
- Not on base, so not on the stage yet: Jularr, FullWorth, Notizen, Drift, HA-Zähler, website.

## Stopped on 13 Dec 23:05 (owner: clean stop by midnight)

- On `dev`: the server review fixes S1-S7 (PR 14, full check on GitHub green; the `%00` test case was dropped because the server refuses it before the app), the Gehalt M1 drafts (14 pages, looked at 1440 light and 375 dark), the Belege drafts. Not deployed: the server still runs 0.2.0-dev.1.
- Next step, exactly: branch `claude/julos-live` (on GitHub, up to date with dev). Run `devq nice -n 10 scripts/live/capture-all.sh julos` there (it waited 50 min for a tier-3 slot tonight and never ran), check desk.html is the shell and only UI scripts are kept, privacy grep, set julos.json (Schreibtisch, Store, Rechner, Freigaben, Zentrale, Einstellungen, Store-Einstellungen), remove `live/julos/shell-stopgap.css`, build, look at 375/1440 light/dark, merge. Then the slice "capture" (D1-D4, D7) of docs/reviews/2026-12-13-FIXES.md.
- Full checks run on GitHub through a pull request: `build.yml` has no `workflow_dispatch`, so `base/tools/check-gh.sh` cannot start it (a dispatch trigger works only once it is on `main`).
- Base asks open: guarded static files helper (replaces StageFiles' own guard, S8); the walkthrough should open `@start` instead of `/` (base decision 609).
- Ready for release 0.2.0 once julos-live is in (owner said yes in this chat; the coordinator bundles releases).
- Full width (16 Dec, branch `claude/full-width`): the stage has no 1500 px cap; in Vergleichen each computer frame takes its column width as virtual width (900 px minimum, scaled down below), shown under the switch.
