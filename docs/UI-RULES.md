# UI rules of the app family

The one place for how every app of the family looks and behaves. **Binding for every chat that builds, changes or draws a screen** (base, every app, JulOS, mockups). The owner's word on the look is written here the same day, with the date; nothing about the look lives only in a chat.

- **Status:** draft of 2026-12-08, shown to the owner as the page "UI-Regelbuch" (project files `design/ui-regelbuch/`). The owner: "sieht gut aus", not yet checked rule by rule. Rules marked *owner* are his own words; rules marked *proposal* turn his criticism into a rule and stand until he changes them.
- **In base** since 2.0.0-dev.35 (2026-12-08, the owner: "Umbau alles go"): `docs/RULES.md` section UI, UI-01 to UI-29 (A1-A9 = UI-01..09, B1-B7 = UI-10..16, C1-C7 = UI-17..23, D1-D6 = UI-24..29), decisions 423 to 426, walkthrough checks for overhang (UI-06) and row height (UI-17), a ceiling on free spacing values. This file stays the readable source and the log; both change together.
- **How to keep it:** every time the owner says something about the look, add a line to the log at the end (date, his words in short, which rule it changes) and change the rule in the same commit. A rule is never dropped silently.
- Phone style is the base's (an Android/iOS mix with our own touch) and stays. The computer is equally important and must feel like a real desktop program.

## A. Basics

- **A1 (owner, 8 Dec)** One look for all apps: graphite, black and white. Colour only for states: green runs, yellow warning, red fault.
- **A2 (owner, 6 + 8 Dec)** Computer dense like a desktop program; phone as today (Android/iOS mix). Both are drawn and checked, neither is an afterthought.
- **A11 (owner, 9 Dec)** On a computer a page uses the full width of the content area: no phone column in the middle of a wide screen ("mobile UI on the desktop", "half a screen"). Lists are tables with columns in words; what is beside the list (week, numbers, cards) goes into a second column on the right.
- **A3 (owner, 8 Dec)** A little airier, but never empty: air between groups, not inside them; no half-empty card.
- **A4 (proposal)** Fixed spacing steps only: 4, 8, 12, 16, 24, 32 px. No free value anywhere, also not in an app.
- **A5 (proposal)** One edge: inside a box the heading, label, field, hint and rows start at the same left edge and end at the same right edge.
- **A6 (owner, 8 Dec "Überhänge")** Nothing sticks out: no part reaches beyond its box or the screen, nothing is cut off hard. The walkthrough checks it.
- **A7 (owner, 7 Dec)** No dividing lines; zebra tint instead.
- **A8 (owner, 8 and 9 Dec)** Status tags as today: icon and word, all the same width. The badge design stays. A status looks as alike as possible wherever it stands (table, panel, card, bar, phone).
- **A10 (owner, 9 Dec)** Never sterile: the look has life (stronger state colours, slight depth). Status tags: strong, saturated colours and a slight shadow in the tag's own colour, light and dark.
- **A9 (proposal)** A page title plus at most three text sizes on a page. Monospace only for addresses and technical values, never mixed into one line with normal text.

## B. Menu and settings

- **B1 (owner, 8 Dec)** Computer: the text side menu on the left (as Caddy). Phone: the pill at the bottom with the names under the icons.
- **B1a (owner, 10 Dec, card)** A phone pill with more places than fit is swiped, and it always starts at its FIRST place on every page; it never scrolls to the current place (so the places do not jump between pages). Chosen over "4 places and More" and "all places narrower". (base decision 444)
- **B1b (owner, 10 Dec)** A menu entry never carries the name of another app of the family (JulOS's host list was called "Rechner" like the Rechner app; the old JulOS called it "Hosts"). Where a thing lives is asked, not guessed.
- **B2 (owner, 8 Dec)** Small sub-parts are tabs at the top of the page, not menu entries.
- **B3 (owner, 8 Dec, said many times)** Settings are never a page of their own without the menu: a click on Settings swaps the left menu for the settings areas; the content of the chosen area is on the right.
- **B4 (owner, 8 Dec)** One way back at one fixed place: computer at the very top of the menu ("‹ Caddy"); phone at the left of the top bar with the title beside it. Never a second arrow beside the page title.
- **B5 (owner, 10 Dec, "said a hundred times")** The person button (also the round letter on the JulOS desktop) opens the settings at the area Account directly. It never opens a menu.
- **B5a (owner, 10 Dec)** On the JulOS desktop, JulOS's own pages (settings and the rest) open as windows like every app, as in the old JulOS.
- **B6 (proposal)** Fixed order of the areas: the app's own (for example Proxy, Certificates) first, then System (People, Connections, Installation), at the bottom Me (Account, Appearance, AI).
- **B7 (proposal)** The foot of the menu holds two things: Settings and the person. The bell is at the top right, as on the phone.

## C. Tables and lists

- **C1 (owner, 8 Dec)** Tables like the Explorer: rows 32 to 36 px on a computer, sortable, columns resizable, multi-select, right-click menu.
- **C2 (owner, 8 Dec "zu wenig Infos")** More information in words: every important property is a column with text (state, target, protection, certificate until, origin). Nothing is said only by a dot or an icon.
- **C3 (owner, 9 Dec; replaces the proposal of 8 Dec)** The important actions of a row are visible on a computer, gladly all, unless they take too much room or are rarely needed: icons in fixed columns, the same icon exactly above the same icon; an action a row lacks leaves its place empty, nothing shifts. Every row also has its own right-click menu. Switches in table size. (No "⋯" menu instead of the visible icons.)
- **C4 (proposal)** One toolbar: search, filters, selection and "review changes" in one row above the table, not boxes of their own.
- **C5 (proposal)** At most one level of indent: groups as a header row, one level below. No boxes inside boxes.
- **C6 (owner, 8 Dec)** A click on a row opens the side panel on the right (closable) with details and actions.
- **C7 (proposal)** Phone: two lines per entry (name, then the most important fact), switch on the right; the rest in the panel from below. No word breaks in the middle.

## D. Pages, cards, forms

- **D1 (proposal)** Cards in one row have the same height and are filled; no loose text or button between cards.
- **D2 (owner, 8 Dec)** The action pill sticks to the bottom: main action, save and the actions for the selection.
- **D3 (proposal)** One save per area, in the pill, not a big button in every card.
- **D4 (proposal; hint changed by the owner, 9 Dec)** Settings in one column, at most about 720 px wide, label above the field, all on one edge. A hint is not a line of its own: see D7.
- **D5 (proposal)** The pill never covers content: the page gets room at the bottom as high as the pill.
- **D6 (proposal)** No chart without data: a short sentence instead of an empty line.
- **D7 (owner, 9 Dec)** No help text under a field by default ("wastes space; you don't always need it"): the example goes into the placeholder, a longer explanation into a tooltip (the ⓘ beside the label). A field and its button stand on one line, with the same height, top and bottom aligned.
- **D8 (owner, 9 Dec)** No floating round button whose purpose is not clear ("what does it do at all"): an action shows its word, or it is the labelled main action in the pill. Never two buttons for the same action on one page.
- **D9 (owner, 9 Dec)** An icon in a button is centred both ways and has the normal icon size of the kit (never shrunk inside a large round button).

## E. File explorer (app Files)

- **E1 (owner, 8 Dec)** The file explorer is "at least like before, a better Windows Explorer": on a computer it works like the old JulOS explorer (a window with the folder tree on the left, back, forward, up, an address bar, a filter, sortable and resizable columns of 32 px rows, list or tiles, multi-select, a right-click menu, keys, drag and drop, upload with progress, the image viewer, the text editor, a status bar); on the phone the place on top and the action pill at the bottom. No extras beyond the old one (no tabs, no preview pane, no two panes, no recycle bin) until he asks.
- **E2 (owner, 9 Dec)** The explorer looks "like Windows 11, but better": the look and layout of the Windows 11 File Explorer (a command bar on top, the address bar with the path as breadcrumbs and the search beside it, the navigation pane on the left, the details view with its columns), in the family's graphite look and the rules A to D. The owner chose on a card (9 Dec) the look PLUS the Windows 11 extras: tabs, a details pane on the right, and a start page with recent files and favourites; these replace E1's "no tabs, no preview pane". Two panes and a recycle bin stay out until he asks.
- **E3 (owner, 9 Dec)** Files is a special app: no classic side menu on the computer and no bottom bar on the phone; the explorer fills the screen and its navigation pane is the menu. The access management ("Personen") is not an item for everyone; where settings go is asked on a card (proposal: an account circle and, for admins, a gear in the top bar).
- **E4 (owner, 9 Dec)** On the phone the actions of a selection stay at the bottom (the action pill); from the Android Files app only the style is taken: selected rows stand as separate rounded cards with a lighter fill and a little space between them, and the top bar says "N ausgewählt" with the total size.
- **E5 (owner, 9 Dec)** The start page shows every place and connection like a drive in Windows ("Dieser PC"): its name, an icon and a bar of the used storage (used of total); more facts per connection (e.g. of a Synology later) may come with it.

## G. Keeping the rules

- **G1 (owner, 8 Dec)** Every rule has a number, is kept here and, after the owner's check, in base `RULES.md` and the agent rules (topic look), with a picture good and bad.
- **G2 (proposal)** The walkthrough measures overhang, spacing steps, row height and edges; red blocks the push.
- **G3 (owner, 6 Dec)** A new screen: mockup computer and phone, the owner's OK, then build. Before it is shown, the chat checks it against this list.
- **G4 (owner, 8 Dec)** Every remark of the owner on the look goes into the log below the same day.

## Log of the owner's words

| Date | What he said (short) | Rules |
|---|---|---|
| 2026-12-06 | Ask which functions first, then mockups; always phone and desktop, today too phone-heavy. | A2, G3 |
| 2026-12-07 | No dividing lines unless they cost nothing. | A7 |
| 2026-12-07 | Docker start page too mobile, not desktop admin information density. | A2, C2 |
| 2026-12-08 | Keep the text side menu; small parts as tabs; Settings swaps the left menu. | B1, B2, B3 |
| 2026-12-08 | Tables like the Explorer, dense but with a little air so it reads well and looks good. | C1 |
| 2026-12-08 | List: table full width, details in a closable side panel. | C6 |
| 2026-12-08 | Action pill sticky at the bottom; status tags with icons and the same width; Caddy's style but not cyan; graphite. | D2, A8, A1 |
| 2026-12-08 | Phone pill needs the names; the background wave goes. | B1 |
| 2026-12-08 | All apps black and white like Caddy for now, a little airier. | A1, A3 |
| 2026-12-08 | Phone style good (Android/iOS mix); badges good; tables too little information yet too dense; odd spacing and overhangs; worst: menu and options behind Settings and the person; settings swap the menu, back at the very top (computer) or left (phone); "make it a real concept and rules". | A2, A4 to A6, B3 to B5, C2, C3, G1 |
| 2026-12-08 | Rulebook looks good; it must stand firmly in UI Designer and be updated whenever he says something. | G1, G4, this file |
| 2026-12-08 | File explorer at least like the old JulOS one, a better Windows Explorer; asked on a card: only what the old one had, no extras. | E1 |
| 2026-12-08 | Docker app: its interface is still worse than the old manager ("Schrott"); the old manager is switched off only when it is not. | no rule change; the Docker app is redone by A to D |
| 2026-12-08 | "Umbau alles go": build the rulebook into base and the apps. | all |
| 2026-12-09 | A status looks as alike as possible everywhere; actions that are there only sometimes must not shift the rows (same icon above same icon); always an own context menu; the most important buttons directly visible, on the computer gladly all unless they need too much room or are unneeded. | A8, C3 (was a proposal, now his words) |
| 2026-12-09 | To-Do Today: nothing is aligned; the plus button at the bottom is strange (what does it do?), its icon small and not centred; text box, description and button on top not aligned; a description is not always needed, so placeholder or tooltip, otherwise it only wastes space. Where are time and repeats? | D4, D7, D8, D9 (time and repeats: To-Do function) |
| 2026-12-09 | To-Do Today on the computer: "what is this mobile UI on the desktop, why half the screen"; how do our different kinds (tasks, chores, checklists, projects) show? | A11, C2 |
| 2026-12-09 | To-Do cards: kind chosen by a switcher at the top of the form; lists work like the Explorer (ticks, multi-select, right-click); one entry on a computer opens in the side panel, "Öffnen" leads to a two-column page; buttons in the pill at the bottom with words; People belongs in Settings. | C1, C6, D2 (confirmed), B6 (now his words) |
| 2026-12-09 | Docker app (cards, as Dockhand): container table with all columns, hideable by right-click on the header; all nine row actions as icons; stacks fold open to their containers as rows; lists live (values change, ticks and search stay); toolbar like Caddy (search, chips with counts, buttons right); machine facts bar on every page; overview = how it runs, what runs badly, what must be done; ports themselves are links; a row click opens the whole page (no side panel, for the Docker app); live logs with pause, search, times, download; networks, schedules, env variables; volumes open in the Files app; all in plain words. | C1, C3; C6 not for the Docker app |
| 2026-12-09 | Docker mockup: "steril ist schlecht", "nicht nach UI-Design" (hand-drawn mockups: draw from real base parts); mobile bad; tags "Müll": colours stronger, slightly coloured shadow. | A8, A10 (new), G3 |
| 2026-12-09 | The file explorer's interface "like Windows 11, but better"; card: look plus the Windows 11 extras (tabs, details pane, start page with recent and favourites). | E2, E1 |
| 2026-12-09 | Files has no classic side menu or phone bottom bar; "what are Personen?!"; settings maybe not needed or all in the top bar; on the phone the chosen rows need a bit of space, as in the Android Files app (the owner's screenshot). | E3, E4 |
| 2026-12-09 | On the phone the actions stay at the bottom, the screenshot was only for the style and the space; how do settings work, especially on the phone?; the start shows every connection as a drive like Windows, with name and storage use, maybe more with a Synology later. | E4, E5 |
| 2026-12-09 | Remote password suggestions: on the phone only small pills above the keyboard, long press opens the actions (view, edit, copy name, password, 2FA one by one); a big sheet over the picture is too much. On the computer the detail panel was far too wide: keep it narrow, simple icons for show and copy are enough instead of text buttons. | C3, C7 (log only, no new rule) |
| 2026-12-10 | Card: the phone pill with six places jumped between pages; answer "swipe, always at the front". | B1a (new) |
| 2026-12-10 | Docker container table: all 14 columns stay; the table scrolls sideways with the name left and the row icons right standing still; every column but the first can be hidden by right-click on the header (none hidden at first). Before: "sieht komplett verbuggt aus" (cramped columns, values touching, English word). | C1, C2 |
| 2026-12-10 | After the switch to the new JulOS: "warum ist Rechner in der JulOS-Seitenmenü?" (the host list was named like the Rechner app) and "wo ist mein Remote-Desktop?". Card asked where the host list goes. | B1b (new) |
| 2026-12-10 | "Die Rechner-App macht alles, wozu ist das in JulOS?" (card answer: host list fully into the Rechner app): the entry left the JulOS menu; JulOS shows nothing about machines. | B1b |
| 2026-12-10 | "Warum sind die JulOS-Einstellungen kein Fenster?" and "wenn ich auf J drücke: hab hundertmal gesagt, kein Menü auf Profil!" | B5 (now his rule), B5a (new) |
