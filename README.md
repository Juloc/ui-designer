# UI Designer

The look of the app family in one place: every part and every screen of every app, on the phone and on the computer, in light and dark and in any colour.

![The screens of an app, phone next to computer](docs/screenshot.png)

- **See before it is built:** each app's real places and pages, drawn from the family's parts with made-up data.
- **Any colour:** pick one colour and every surface, tag, chart and shadow follows it, as in every app.
- **Phone and computer side by side**, light and dark.
- **The real kit:** the parts come from base's look kit, so an approved screen is built exactly as shown.
- **Private:** you sign in like in every app of the family; nobody else sees the designs.

## Install

You need Docker with Compose. In the folder of this repository:

```bash
docker compose up -d --build
```

```bash
docker compose logs app
```

Open `http://localhost:8080`. At the first start the setup asks for the setup code from the log, then creates the first account
(password, authenticator app, recovery codes). After signing in you see the stage. There is nothing to configure in files.

For anything but this machine, put a reverse proxy with HTTPS in front and set its address in the app (Settings, Installation, trusted proxies).

**Update:** get the new version of the repository and run `docker compose up -d --build` again.

**Backup:** the accounts are in two volumes, `db` (the database) and `data` (the server's key file). Back up both.

## More

- Working on UI Designer, and how an app's screens are added: [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md), [docs/HOW.md](docs/HOW.md)
- Putting it on a server: [docs/DEPLOY.md](docs/DEPLOY.md)
- What changed in each version: [CHANGELOG.md](CHANGELOG.md)
- How every app of the family looks and behaves: [docs/UI-RULES.md](docs/UI-RULES.md)
- The rules of the app family: [base/RULES.md](base/RULES.md)
