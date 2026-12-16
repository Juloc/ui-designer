# Proposal: design values for the base, from the comparison view (2026-12-16)

**A question for the owner (C-04). Nothing here is applied.** Base, JulOS, Docker and Finanzen stay as they are; only the designer shows the values (`designer/src/compare/variants.css`). Look at the pictures first: stage, JulOS, "Desktop (Fenster, echt)", "Vergleichen" (`scripts/compare-serve.sh`, then `#julos/0?cmp=1,2`; Docker: `#docker/9?cmp=1,2`).

Sources: JulOS `origin/dev` 28c32fa2 (kit 2.0.1-dev.61, window mode, capture in `designer/src/live/julos-desk/`), Docker app `origin/dev` cfe8faf (`live/docker-start/`), Finanzen Start (`live/finance-start/`), base `origin/dev` abc64f31 (read with `git show`, not edited).

## 1. The values (from the hand-drawn study `vergleich.html`)

| Token (name open) | Light | Dark | Used for |
| --- | --- | --- | --- |
| `--v` (known icon tile) | `#eee9ff` | `#463660` | tile behind a known app's symbol |
| `--violet` (known icon symbol) | `#724ade` | `#d0bbff` | the symbol on that tile |
| `--tint` | `#dcd3ff` | `#493479` | soft selection (end), top edge (variant 2) |
| `--end` | `#f0edff` | `#323044` | soft selection (start), fade of the top edge |
| `--mint` | `#d4f5ea` | `#154c40` | app tile (Finanzen, Docker), card corner |
| `--up` | `#08744b` | `#71e6b8` | symbol on the mint tile, incoming money |
| `--edge` / `--glow` | `#ffffffd9` / `#114a3412` | `#ffffff14` / `#0d0a2445` | inner top edge, soft shadow of a tinted card |

| | 1 Dezent | 2 Mehr Farbe |
| --- | --- | --- |
| JulOS desk | known icons (`data-app="julos.*"`: wall, dock, launcher, phone) tinted `--v`/`--violet`; JulOS's own `icon.svg` in the title bar of its windows; launcher = one solid `--surface`; selected wall icon = gradient `--end` to `--tint` | as 1, plus a layer at the top edge: radial `--tint` 70 % at the top right and a fade `--end` 60 %, top 46 % of the wall (phone: of the launcher); the launcher panel gets the same on its top 52 % |
| Finanzen / Docker | app tile `.btile` mint (`--tile`, `--accent-ink`), incoming money `--up` | as 1, plus faint mint (38 % to transparent over 160 px) at the top of `.shell-main` |
| Unchanged in both | positions, sizes, fonts, contrasts, data, interaction; a linked app (UUID id) keeps the kit tint and its letter (KIT-04) | |

## 2. Does the same value recur in a second app? (Docker, measured)

Computed styles in the frames, light and dark, same `variants.css`: `.btile` background and symbol colour of Docker `Stacks` equal those of Finanzen Start (`rgb(212,245,234)` / `rgb(8,116,75)`; dark `rgb(21,76,64)` / `rgb(113,230,184)`), and the head tint of variant 2 is identical (`linear-gradient(mint 38%, transparent 160px)`).
- **Recurs:** app tile colour, head tint (both through the kit's own classes `.btile`, `.shell-main`).
- **Does not recur:** the amount card (`.hero2`, `.group-card`): Docker has no such card, so there is no target. That value stays Finanzen's.
- **Not decided by measuring:** mint means money in Finanzen. For Docker it works mechanically; whether Docker wants mint or an own hue is the owner's call.

## 3. Where it would go in base (read from `origin/dev`)

- `src/Base.Ui/Kit/tokens.css` lines 77-78: `--ico-bg`, `--ico-fg` (one tint from `--accent-base`). New tokens beside them for the table above (light-dark pairs, COLOR-01: colours from the base's tokens only). Open: a fixed violet is not derived from the app's accent (JulOS is graphite). It needs a token such as a desk hue, or the values stay fixed.
- `src/Base.Ui/Kit/kit.css`: `.ico.themed` (line 3801), `.ico.fold` (3765-3767), `.d-icons .tl.sel` / `:focus-visible` (3858), `.d-start` (4031), `.d-wall` (3807-3818, both pseudo elements are taken, so a top layer goes on `.d-work::before`), `.launcher` (4042), `.btile` (152, 2886), `.shell-main` (112).
- `src/Base.Ui/Components/AppGrid/AppGrid.cs`: `AppEntry`, `AppIcon` (keys: id, symbol). `Grid.js` `#tile` writes `data-app` for found tiles; the server-written found tiles of a search have none, so no rule can key on them (the capture shows them grey in 1 and 2).
- `src/Base.Web/AppIcons.cs`: the only real motif in a JulOS capture is `/icon.svg` of the app itself (a blue bookmark). A linked app's icon comes through the icon door from its origin and is not in a capture.

## 4. What KIT-04 would need (question)

KIT-04 today: "An app's icon on the desk is one kit symbol (`AppEntry.Symbol`) in the theme's tint, never a foreign picture"; the history text adds "the same for every app (not one colour per app)" and "no `img`". The study needs one of:
1. **Tint per known id** (no pictures): a small table of known local ids with their own tint. Breaks "not one colour per app"; keeps "no image", SEC-02 and the letter for unknown apps. Cheapest; this is what variants 1 and 2 show.
2. **A local motif for known ids** (an `img` or mask from an embedded resource, never from an app's metadata): needs the rule to allow an image for ids the host embeds; JulOS has only its own `icon.svg`, so the other places would need new art.
3. **Keep KIT-04 as it is**; take only the launcher, selection and top edge (no icon colour change).

Also: with a coloured stage accent, known icons stay violet while linked apps follow the accent (seen in the picture); decide whether known tiles should follow the accent hue instead.

## 5. Not checked / open

Real coloured icons of linked apps (offen: needs the app's origin and an allowed rule); JulOS on a real phone; the study's colour art in `julos-icons` (not a JulOS resource, not used). Values were looked at in the designer only, not in a JulOS build. A base change is its own order (C-14); nothing was written there.
