# Changelog

Versions follow SemVer. The version stands in `Directory.Build.props`.

## 0.2.0-dev.10 (pre-release)

- The newest shared base (2.0.1-dev.135): one look with the other apps, back leads where you came from, and a refused permission says why.

## 0.2.0-dev.9 (on dev)

- Stage made simple (owner, 19 Dec): row 1 holds only the apps and the tab "Alle Elemente" (the catalogue of the kit examples). Row 2: the page chips of the app, **Neu | Beide | Alt**, **Handy | Computer**, **Hell | Dunkel** and a menu "Mehr". One status line says what is shown ("Neu: feat/look-pages · Stand ea00107 · vor 3 Min"). The choice stays in the address and in this browser.
- "Neu" is the newest capture, "Alt" the capture the image carries (shown only on Basis and only when it is another commit than the newest one), "Beide" side by side (stacked on a phone) and scrolling together. The server gives the image copy under `/live-image/` (behind the session like `/live/`).
- "Mehr" holds: Stand and "Zweig wählen" with "Neu einlesen", the GitHub token field, "Varianten prüfen" (the old comparison view with variants, tables, charts, tokens; "Varianten beenden" leaves it) and the colour.
- The "Elemente" page is no longer a tab (`#els` still opens it).

## 0.2.0-dev.8

- Stage: the bare address of the stage opens where this browser was last (app, page, view; kept in `localStorage`), the first time on "Basis". The address stays short.
- The new state comes by itself: the app looks every two minutes at the head of the base branch of the newest capture (`dev` when there is none) with the stored token and starts a capture when the head differs from the capture's commit (one job at a time, a failed head is not tried again until it moves). The stage shows "Neuer Stand wird geladen ..." meanwhile and draws the frames again when it is in. The button stays as the manual way.
- Capture polling every 3 s instead of 5 s. The workflow itself measured 71 s on GitHub (no change needed).

## 0.2.0-dev.7

- Stage, "Basis": the button "Neu einlesen" with a branch field (default `dev`). The server starts the workflow `capture-base.yml` on GitHub Actions, which builds the base's StartApp of that branch on a throwaway database and uploads the pages; the app downloads them into its data volume (`/data/capture`) and the stage serves them before the copy in the image. Live steps, one job at a time, the old capture stays until the new one is checked whole. No new image, version or deploy for a new look of the base. Needs once a GitHub token (docs/DEPLOY.md, step 6).
- `scripts/live/capture-compare.sh`: `CAP_SRC`, `CAP_COMMIT`, `CAP_DEST` for a capture from a folder already checked out.
- docs/DEPLOY.md: step 5, sign-in through JulOS (the live design address asked for its own name and password because the app was never connected to the centre).

## 0.2.0-dev.6

- Same as dev.5 with the stage site rebuilt (the dev.5 build failed on a stale designer/site).

## 0.2.0-dev.5 (on dev)

- Stage: "Basis" taken new from base feat/look-pages ea001077 (phone bar sized like the approved mockup). New in the comparison view: owner-pickable variants per side for table rows (1 Ruhige Liste, 2 Karten-Zeilen, 3 Eingelassen) and charts (1 Kräftig 3D, 2 Kräftig flach, 3 Ton in Ton), `designer/src/compare/base-variants.css`.

## 0.2.0-dev.4 (on dev)

- Stage: "Basis" taken new from base feat/look-pages 17b0fbb9 (table header sits right and sticks).

## 0.2.0-dev.3 (on dev)

- Stage: "Basis" shows the base's new look (branch feat/look-pages, 557dc033, kit 2.0.1-dev.66): taken new, with two more pages, Konto and Darstellung.

## 0.2.0-dev.2 (on dev)

- Stage: token-variant view (variants of the base tokens shown side by side).
- Base 2.0.0.
- Stage: "Basis" shows pages of the base's StartApp twice (Seite A and B) with token values: a panel per side lists the tokens of base's `tokens.css`, a changed value shows live in the real page (375 and 1280, light and dark), "Diff kopieren" gives the changed lines for base.
- Stage: the real pages of every app taken new, in German: KI, To-Do, Caddy, Docker, Finanzen, Pages, Kalender, and new Dateien and Remote. The JulOS drafts are German too.

## 0.2.0-dev.1 (on dev)

- Base 2.0.0-dev.68.
- The app can be installed from the JulOS store.
- Stage on the phone: a short header that scrolls away; the app choice and the page buttons are one row each that you swipe. The chosen app stays marked, also after a reload; the stage remembers the app and page in the address.
- Stage: the old docker (two drafts), julos-shell and kit 1.5 apps are gone; "docker-app" is called "Docker".

## 0.1.3 (2026-12-04)

- Stage: the Kalender app now shows 13 pages in the look of base's 1.4.0 kit (calendar list with a detail page, words as an entry, fixed dates, access words), phone and computer, light and dark.

## 0.1.2 (2026-12-04)

- Stage: app "Kit 1.5 (Vorschlag)" with live pages of base's kit before and after the seven kit points (preview only).
- Stage: JulOS mockups (Pixel-style phone home, phone remote desktop, apps store with the open Community store); Kit 1.5 preview with the flat page and the icon on every text button.

## 0.1.1 (2026-12-03)

- Base 1.3.1, with the password eye, Copy and Download of the recovery codes, and the big code field back.

## 0.1.0 (2026-12-03)

- The designer is an app of the family: sign in with the base, then the same stage as before (every screen of every app, live pages, colour, light and dark, phone and computer).
- Made from base 1.3.0 with `new-app.sh`.
