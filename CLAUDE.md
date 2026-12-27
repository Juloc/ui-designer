# UI Designer: start here

Shows every part and screen of every app of the family, phone and computer, light and dark, in any colour, so the owner sees a screen before it is built.

Built on the shared framework. base version: **2.0.1-dev.145** (the copy in `base/`, never edited here).

**Read first:** [base/START.md](base/START.md) (how an app is built; until this copy has it, [base/RULES-INDEX.md](base/RULES-INDEX.md)), then [docs/STATE.md](docs/STATE.md) (what runs, what is open).

## Special here

- `designer/site` is generated: change `designer/src`, run `python3 -I designer/src/build.py` and commit both.
- The app keeps no data (no tables); the stage is served behind the sign-in with its own content policy (`StageFiles.cs`).
- Every screen shows made-up data only, also the captures of real apps (`scripts/live`, `designer/src/live`).
- `docs/UI-RULES.md` collects the owner's remarks on the look of all apps: write a new one there, rule and log, the same day.

## Where things are

| Path | What |
|---|---|
| `designer/src` | stage, kit, app screens, `build.py` |
| `designer/src/apps` | one file per app with its screens (`docs/HOW.md`) |
| `designer/src/live` | captured real pages |
| `designer/src/compare` | variants for comparing looks |
| `designer/site` | what `build.py` makes |
| `scripts/live` | captures the apps' pages |
| `src/UiDesigner/Pages/Stage` | serves the stage |
| `deploy/stack` | the Compose stack |

## Look up when needed

- [docs/UI-RULES.md](docs/UI-RULES.md): look and behaviour rules of the family
- [docs/HOW.md](docs/HOW.md): how to add an app's screens
- [docs/DECISIONS.md](docs/DECISIONS.md): why things are as they are
- [docs/DEPLOY.md](docs/DEPLOY.md): deploying
- [docs/proposals/2026-12-16-design-values.md](docs/proposals/2026-12-16-design-values.md): design values, waiting for the owner
