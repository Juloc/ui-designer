# State (hand-over page, short)

Paused on 12 Dec 2026 by the owner's decision (side apps wait; focus on JulOS, the main apps, To-Do and Calendar).

## Done and running

- 0.2.0-dev.1 on `dev` and on the server: base 2.0.0-dev.68, store entry `store/install.json`, image built on `-dev.N` tags too, the stage on the phone with a compact header (one swipeable row for apps and one for pages), the chosen app stays marked and is kept in the address, old variants removed (docker-v1, docker-v2, julos-shell, kit15).
- The server stack was updated with a database dump beside the compose file and a "way back" line to 0.1.3.

## Open

- `base/tools/check.sh` is red on one walkthrough behaviour only (LESSONS: the base's walkthrough opens `/`, which is the stage here, not a page with the shell). It needs a change in the base tool.
- Slice 2+3 (branch `claude/designer-live`): `scripts/live/capture-all.sh` recaptures every base app from its `origin/dev` in German (`capture.sh` now signs in with base 2.0's two steps and takes an optional seed; `seeds/calendar.sql` is new). The first capture run stopped half-way: its pages are in the worktree, NOT committed and NOT checked for privacy. Go on by running `devq nice -n 10 scripts/live/capture-all.sh`, then the privacy grep, then look at every app at 375 and 1440 px, light and dark.
- Still to do in that slice: the new apps Dateien and Remote in `designer/src/apps/`, JulOS desk and phone home from base's start app, German texts of the JulOS mocks that stay.
- The Gehalt chief may add its M1 drafts on a branch `gehalt-m1-drafts` (new files only, no `designer/site`); waits too.
- Not on base, so not on the stage yet: Jularr, FullWorth, Notizen, Drift, HA-Zähler, website.
