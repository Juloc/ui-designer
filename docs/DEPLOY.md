# Deploying (nothing here is done by this repository)

The owner's stack repository takes `deploy/stack/docker-compose.yml`; the image comes from the release workflow. Nothing is pushed from a developer's machine. Host names here are examples (`designer.example.com`).

- `.github/workflows/release.yml`: on a tag `vX.Y.Z` or a dev tag `vX.Y.Z-dev.N` that equals `<Version>` in `Directory.Build.props`, it checks the stage and the stack file, builds and tests the code, then, in a second job that alone holds the right to write packages, builds and pushes `ghcr.io/juloc/ui-designer:<version>` (a dev tag gives an image such as `ghcr.io/juloc/ui-designer:0.2.0-dev.1`; a dev tag is a GitHub pre-release).
- `store/install.json`: the entry for the JulOS store (label "UI Designer", the image above, the same stack as `deploy/stack/docker-compose.yml` with the image filled in by the store, service `app`, port 8080, reached from the home network, data volume `data`, owner of the data folder UID 1654 = the `APP_UID` of the .NET runtime image the Dockerfile uses).
- `deploy/stack/docker-compose.yml`: stack name `ui-designer`, two services (`app`, `db`) and two volumes (`data`, `db`). No published port: the app joins Caddy's external network `proxy` and Caddy reaches it as `ui-designer-app-1:8080`. `scripts/check-stack.sh` holds the file to the rules, to the version in the code and to the same stack in `store/install.json`.

## What the owner does

1. **Release** (his yes): raise the version in `Directory.Build.props`, the tag in the stack file and the date in `CHANGELOG.md` together, then tag `vX.Y.Z`.
2. **Stack:** the stack file into the stack repository (the server runs the designer as a base app, 0.2.0-dev.1); the stack's own network gets its fixed subnet there only. On an update only the image tag changes.
3. **Proxy:** the route of the designer's host name in Caddy points to `ui-designer-app-1:8080` (a plain `reverse_proxy`, `Host` unchanged, `X-Forwarded-Proto: https`). Then, in the app, Settings, Installation: Caddy's network as the trusted proxy.
4. **First account:** `docker compose logs app` shows the setup code once; entering it at the address makes the administrator.
5. **Backups:** both volumes.
