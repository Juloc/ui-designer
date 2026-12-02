# UI Designer

The look of the app family in one place: every part and every screen of every app, on the phone and on the computer, in light and dark and in any colour.

![The screens of an app, phone next to computer](docs/screenshot.png)

- **See before it is built:** each app's real places and pages, drawn from the family's parts with made-up data.
- **Any colour:** pick one colour and every surface, tag, chart and shadow follows it, as in every app.
- **Phone and computer side by side**, light and dark.
- **The real kit:** the parts come from base's look kit, so an approved screen is built exactly as shown.

## Run it

It is a static site. Build it and serve the `site` folder with any web server:

```
python3 -I src/build.py
docker run --rm -p 8109:80 -v "$PWD/site:/usr/share/nginx/html:ro" nginx:1.31.10-alpine
```

Then open `http://<your server>:8109`.

## More

- [docs/HOW.md](docs/HOW.md): how an app's screens are added.
- `scripts/deploy.sh <stack-repo>`: build and copy the site into a stack repository for a server.
