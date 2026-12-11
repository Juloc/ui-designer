# Working on UI Designer

An app of the family on base 2.0.0-dev.68 (a copy in `base/`): one container plus PostgreSQL. It has no data of its own; it serves the designer behind the base's sign-in.

- Rules: [CLAUDE.md](../CLAUDE.md) and [base/RULES.md](../base/RULES.md). How a page, a service and a component are written: [base/GUIDE.md](../base/GUIDE.md). Why it is built this way: [DECISIONS.md](DECISIONS.md).
- **The designer** is in `designer/`: `designer/src/` (the stage, the kit, the apps' screens as `apps/*.json`, the live pages) and `designer/site/`, what `python3 -I designer/src/build.py` makes of it (run it from anywhere, then commit the result; CI checks it). How screens are added: [HOW.md](HOW.md).
- **The app** is in `src/UiDesigner/`: its definition and the four calls of the base in `UiDesignerHost.cs`, the files of `designer/site/` served behind the session in `Pages/Stage/StageFiles.cs` (the csproj copies them beside the app as `stage/`), the settings page, the texts in `Texts/`. `base/` is a copy of the base and is not edited here.
- Run without Docker: a PostgreSQL, then `BASE_DB="Host=...;Database=...;Username=...;Password=..." dotnet run --project src/UiDesigner`.
- Before every push: `base/tools/check.sh` (the build, the file rules, the tests with the page budgets, the walkthrough; `--quick` leaves the walkthrough out). Its last line is `check: green` or `check: red (...)`. The file rules need the base repository next to this one (`BASE_REPO=<path>` names it).
- The tests (`tests/UiDesigner.Tests/`): `PageBudgetTests` (the pages of the app) and `StageTests` (nothing of the designer is public, the stage and a live page are served with their own policy, the base's pages keep the strict one, no way out of the folder). The walkthrough (`scripts/walkthrough-pages.txt`) loads the stage's kit demo and live pages of two apps in a browser, signed in, at three widths.
- The stack file: `scripts/check-stack.sh`. Putting it on a server: [DEPLOY.md](DEPLOY.md).
- The README is the product page (DOC-01 to DOC-04): change it and its picture when what the app does or looks like changes.
