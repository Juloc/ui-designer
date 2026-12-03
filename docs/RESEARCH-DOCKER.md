# What container managers do well (research 2026-12-03, text only)

- Summary tiles per host at the top (running, stopped, unhealthy, disk) — Dockhand.
- Stack-first list with start/stop/restart per stack — Dockge; a stack opens to its containers — Portainer.
- Load (CPU, memory, network, disk I/O) on the container's own page, live — Portainer; host thresholds with alerts — Komodo.
- Live progress output while an action runs (pull, up, down) — Dockge.
- Live logs per container — Dockhand, Komodo.
- A "newer image available" badge on the container; update with a database backup first — Dockhand.
- Git sync by webhook plus polling; never force-overwrite by default — Portainer (V2 for us).
- Avoid: dense admin menus; stats without any history; actions without visible progress.
