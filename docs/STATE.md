# State (hand-over page, short)

Paused on 12 Dec 2026 by the owner's decision; on 13 Dec he chose to go on with slice 2+3 (live pages).

## Done and running

- 0.2.0-dev.1 on `dev` and on the server: base 2.0.0-dev.68, store entry `store/install.json`, image built on `-dev.N` tags too, the stage on the phone with a compact header (one swipeable row for apps and one for pages), the chosen app stays marked and is kept in the address, old variants removed (docker-v1, docker-v2, julos-shell, kit15).
- The server stack was updated with a database dump beside the compose file and a "way back" line to 0.1.3.

## Open

- `base/tools/check.sh` (13 Dec, base 2.0.0-dev.68): build, file rules, budgets and tests green; the walkthrough is red only on `designer/site/kit/demo.html`: its 'Cancel' and 'Save and add another' buttons have no icon (KIT-03). The kit demo comes with the old kit; renew it with the base 2.0.0 sync.
- Slice 2+3 done on 13 Dec: every base app (KI, To-Do, Caddy, Docker, Finanzen, Pages, Kalender, Dateien, Remote) recaptured from its `origin/dev` in German with `devq nice -n 10 scripts/live/capture-all.sh`; the stage lists follow the captured pages; Dateien and Remote are new on the stage; the JulOS mock pages are German. Looked at 375 and 1440 px, light and dark.
- Left from that slice: JulOS desk and phone home from base's start app (not decided with the owner yet). Dateien shows an empty folder and Remote only its "not connected" state (their seeds have no files or JulOS link). Fewer pages than before for Kalender, Finanzen, Pages: the capture list in `capture-all.sh` names only the pages that exist on each app's dev now.
- Branch `receipts-drafts` (Belege drafts, new files only) waits for review and merge.
- The Gehalt chief may add its M1 drafts on a branch `gehalt-m1-drafts` (new files only, no `designer/site`); waits too.
- Not on base, so not on the stage yet: Jularr, FullWorth, Notizen, Drift, HA-Zähler, website.

## Paused on 13 Dec 17:10 (coordinator: token limit); go on after midnight

- On `dev` (pushed 7271c42; local, not pushed: merge of claude/fix-stage 58bd6fc): base 2.0.0, designer kit 2.0, all live pages recaptured, Belege drafts, review fixes D5-D10.
- Full check on base 2.0.0: green except one walkthrough behaviour that opens `/` instead of `@start` (base fault, base builds it as decision 609, comes in dev.4).
- Branch `claude/fix-server` (worktree ../ui-designer-fix-server): S1-S7 built, diff read by the chief, quick check NOT run yet (devq withdrawn). Next: `devq nice -n 10 base/tools/check.sh --quick` there, then merge.
- Branch `claude/julos-live` (worktree ../ui-designer-julos): capture-all.sh takes julos at its repo root (pages desk, store, hosts, approvals, centre, settings, store-settings). Capture NOT run yet. Next: `devq nice -n 10 scripts/live/capture-all.sh julos`, check desk.html is the shell, KEEP only UI scripts, privacy grep, julos.json (Schreibtisch, Store, Rechner, Freigaben, Zentrale, Einstellungen, Store-Einstellungen), build, look 375/1440 light/dark. This removes the last stopgap (live/julos/shell-stopgap.css).
- After julos-live: slice "capture" (D1-D4, D7 capture parts) from docs/reviews/2026-12-13-FIXES.md.
- Base asks open: guarded static files helper (replaces StageFiles' own guard, S8).
- Ready for release 0.2.0 once julos-live and fix-server are in and the full check is green (owner said yes in this chat; coordinator bundles releases).

## Move back to the dev VM (13 Dec 17:45)

- On GitHub: `dev` (checked work), `claude/fix-server` and `claude/julos-live` (WIP, unchecked, next steps above). The 4 old branches (base-16-mockup, caddy-locked-hosts, two project-thread julos-shell mockups) stay unmerged on purpose.
- Only on the old PC, not needed: screenshots and logs in the chat's scratch folder, the walkthrough pictures in ~/.local/share/base-walkthrough/ui-designer. No keys or access were set up for this repo.
- Running deploys: none. The server still runs 0.2.0-dev.1.
