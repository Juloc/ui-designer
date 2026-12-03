# Deploying (nothing here is done by this repository)

The owner's stack repository takes `deploy/stack/docker-compose.yml`; the image comes from the release workflow. Nothing is pushed from a developer's machine. Host names here are examples (`designer.example.com`).

- `.github/workflows/release.yml`: on a tag `vX.Y.Z` that equals `<Version>` in `Directory.Build.props`, it checks the stage and the stack file, builds and tests the code, then builds and pushes `ghcr.io/juloc/ui-designer:X.Y.Z`. Until the first release the version is `0.1.0-dev` and no image exists.
- `deploy/stack/docker-compose.yml`: stack name `ui-designer`, two services (`app`, `db`) and two volumes (`data`, `db`). No published port: the app joins Caddy's external network `proxy` and Caddy reaches it as `ui-designer-app-1:8080`. `scripts/check-stack.sh` holds the file to the rules and to the version in the code.

## What the owner does

1. **Release** (his yes): raise the version in `Directory.Build.props`, the tag in the stack file and the date in `CHANGELOG.md` together, then tag `vX.Y.Z`.
2. **Stack:** the stack file into the stack repository, replacing the static nginx stack of the designer; the stack's own network gets its fixed subnet there only.
3. **Proxy:** the route of the designer's host name in Caddy changes from the nginx container to `ui-designer-app-1:8080` (a plain `reverse_proxy`, `Host` unchanged, `X-Forwarded-Proto: https`). Then, in the app, Settings, Installation: Caddy's network as the trusted proxy.
4. **First account:** `docker compose logs app` shows the setup code once; entering it at the address makes the administrator.
5. **Backups:** both volumes.
