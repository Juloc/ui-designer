# Lessons

What went wrong in this app, so it happens once (DOC-06). Three lines each: what happened, why, what prevents it now. Read this and `base/LESSONS.md` before work. Nothing private (SEC-06).

## The base's walkthrough assumes a page of the base at "/"

- **What happened:** with the stage at `/` (not a page of the base), `base/tools/check.sh` is red on one behaviour, "the current place stands inside the pill of a phone": the walkthrough opens `/` for its behaviours and looks for the base's shell there, while `@start` in `scripts/walkthrough-pages.txt` is read only for the sign-in check and the list of pages.
- **Why:** base 1.3.0 expects the home of an app to be a page of the base; the designer's home is a static file served behind the session.
- **What prevents it now:** nothing in this app; told to the base chief chat (the behaviours should open the `@start` page, or skip when it has no shell).
