# riverxia.sh

Personal site of **riverxia** (river). Hand-made 90s-geocities-style pages, pre-rendered to plain
HTML/CSS. One tiny inline script (the visitor counter), no trackers, no framework.

| site | what |
|------|------|
| `riverxia.sh` | home: about, awards, skills, latest posts |
| `blog.riverxia.sh` | blog (markdown posts in `posts/`) |
| `projects.riverxia.sh` | projects |
| `uses.riverxia.sh` | tools, languages and infra |
| `dots.riverxia.sh` | dotfiles gallery + `curl -s dots.riverxia.sh \| bash` installer (dots/install.sh) |
| `paste.riverxia.sh` | text pastebin on a Durable Object (worker/paste.js) |
| `guestbook.riverxia.sh` | open guestbook on a Durable Object (worker/guestbook.js) |

## Layout

- `comments.js` — blog comments (Firestore), loaded on post pages. `guestbook-client.js` — the guestbook page (served from guestbook.riverxia.sh).
- `build.py` — static generator (Python 3 with Markdown and Pygments). Content data (about, awards,
  projects, ...) lives at the top of this file.
- `style.css` — the one stylesheet, copied into each site.
- `render_math.js` + `package.json` — build-time KaTeX: `$inline$` and `$$display$$` math in posts becomes static HTML (no client-side math script).
- `posts/<slug>.md` — blog posts; the filename is the url (`blog.riverxia.sh/<slug>`). front matter: `title`, `date`, `description`, `tags`. `time: HH:MM` (optional) orders posts that share a date, newest first; the date on the page never shows it. `id:` is only set on the first 16 posts: it's their old numeric comment key, so existing comments stay attached. new posts need no `id` (comments are keyed by slug). old `/postN` urls redirect to the slugs via `dist/blog/_redirects`.
- `assets/` — images used by posts.
- `offline.py` — builds one self-contained `dist/blog-offline.html` with every post (css, math fonts and images embedded) for offline reading: `python3 offline.py`.
- `tui/format-post.awk` — converts posts to 76-column terminal text during the build. The terminal reader opens the generated `<slug>.txt` in a pager.
- `deploy.sh` — build and deploy all three sites.

The visitor counter is one Firestore REST call (`counters/visits`, project `riverxia-dev-portfolio`),
once per browser session. Firestore rules needed:

```
match /counters/visits {
  allow read: if true;
  allow create: if request.resource.data.count == 1 && request.resource.data.keys().hasOnly(['count']);
  allow update: if request.resource.data.count == resource.data.count + 1 && request.resource.data.keys().hasOnly(['count']);
}
```

The guestbook is `worker/guestbook.js` on `guestbook.riverxia.sh`: one SQLite Durable Object (class `Guestbook`) holds the entries and the rate-limit
counters, so a signed entry is readable immediately (KV listings lag by up to a minute, which is why it moved off KV). Anyone can sign and
entries appear right away; abuse is limited per hashed ip (3/hour, 30s apart), plus a global 100/hour cap, length limits, reserved names, a
2-link cap and a honeypot. Admin delete: click `[admin]` on the page and sign in with the same Google login as the blog comments. The client sends its Firebase ID token and the
worker verifies it (RS256 signature against Google's securetoken keys, audience, issuer, expiry) and checks `sha256(email)`. Firebase Auth must list
`guestbook.riverxia.sh` under authorized domains for the popup login to work.
The client is `guestbook-client.js`. From a terminal: `curl guestbook.riverxia.sh`, `curl -d name=you -d message=hi guestbook.riverxia.sh`.

## Develop

You can use either **Buck2** or **Make**:

### Using Buck2:
```sh
buck2 run :check       # sanity check posts, tags, front matter
buck2 run :build       # build static assets + compile Rust server
buck2 run :test        # run full end-to-end local test suite
buck2 run :preview     # launch single Rust backend for local browsing (http://localhost:8000/)
```

### Using Make / Cargo:
```sh
make check
make build
make test
make preview           # opens single Rust backend at http://localhost:8000/
```

## Deploy

Each of `dist/www`, `dist/blog`, `dist/projects`, `dist/uses` is its own Cloudflare Worker (static assets):
`riverxia-www`, `riverxia-blog`, `riverxia-projects`, `riverxia-uses`, `riverxia-dots`, `riverxia-paste`, `riverxia-guestbook`, bound to the seven hostnames (deploy-site.sh attaches a missing custom domain through the CF API).
`riverxia-www` and `riverxia-dots` also run `worker/front.js` on `/`: curl/wget get the bash script (`tui/riverxia.sh` or `dots/install.sh`), browsers get the page. `riverxia-paste` is `worker/paste.js` with a SQLite Durable Object `PasteStore`.

```sh
export CLOUDFLARE_ACCOUNT_ID=...
export CLOUDFLARE_API_TOKEN=...   # needs Workers edit
./deploy.sh                       # build.py --prod, then wrangler deploy x3
```

Adding a post: drop `posts/<slug>.md` (no number needed) and deploy.

## GitHub Pages

Run `make deps`, then run `python3 build.py --pages` with the Python interpreter
that has the build dependencies installed (usually `.venv/bin/python3`). Publish
the contents of `dist/pages-build/www/` (including `.nojekyll`) to the root of
`main` in `TogiFerretFerret/togiferretferret.github.io`. Pages publishes from
`main` at `/`. Rebuild and push the output to publish source changes.

In Firebase project `riverxia-dev-portfolio`, add `togiferretferret.github.io`
under Authentication → Settings → Authorized domains. Keep Anonymous and
Google enabled under Sign-in method. If the browser API key has HTTP-referrer
restrictions, add `https://togiferretferret.github.io/*` to its allowed websites.

Add this match inside the existing Firestore `match /databases/{database}/documents`
block. Replace `OWNER_FIREBASE_UID` with the Google-sign-in user's UID from
Authentication → Users. The Pages guestbook starts with an empty collection.
The original guestbook stores its entries in Cloudflare.

```
match /guestbookEntries/{entryId} {
  allow read: if true;
  allow create: if request.auth != null
    && request.resource.data.keys().hasAll(['name', 'message', 'website', 'timestamp'])
    && request.resource.data.keys().hasOnly(['name', 'message', 'website', 'timestamp'])
    && request.resource.data.name is string
    && request.resource.data.name.size() > 0
    && request.resource.data.name.size() <= 49
    && request.resource.data.message is string
    && request.resource.data.message.size() > 0
    && request.resource.data.message.size() <= 499
    && request.resource.data.website is string
    && request.resource.data.website.size() <= 199
    && (request.resource.data.website == ''
        || request.resource.data.website.matches('(?i)https?://[^ ]+'))
    && request.resource.data.timestamp == request.time;
  allow delete: if request.auth != null
    && request.auth.uid == 'OWNER_FIREBASE_UID';
}
```

The Firestore rules validate submissions and restrict deletion to the owner. The original
Cloudflare guestbook's per-IP and global rate limits are specific to its backend.
