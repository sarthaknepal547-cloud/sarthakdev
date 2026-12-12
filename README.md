# Sarthak Dev Nepal — Personal Website

My personal lifestyle site: a little corner of the internet for my daily life, writing,
photography, and the things I love doing.

**Live site → [sarthaknepal547-cloud.github.io/sarthakdev](https://sarthaknepal547-cloud.github.io/sarthakdev/)**

---

## About

This is a single-page personal website built with plain HTML, CSS, and JavaScript — no build
step, no frameworks, no dependencies. It is hosted for free on GitHub Pages straight from the
`main` branch.

## Rooms

The site is a 3D animated hub, not a scrolling page. Six rooms open as full-screen
spatial views:

| Room | What's there |
| --- | --- |
| **Photos** | Masonry gallery with lightbox |
| **Writing** | Blog posts, opened in a reader overlay |
| **Motion** | Video and audio (YouTube/Vimeo embeds, or link cards) |
| **About** | Intro, facts, and hobbies |
| **Study** | College / course timeline |
| **Contact** | Email, phone, map, socials, and a form |

## Tech stack

- **HTML5** — single `index.html`
- **CSS3** — custom properties (theme colors), flexbox/grid, responsive media queries
- **Vanilla JavaScript** — mobile menu, smooth scrolling, scroll animations, image modal, form handling
- **Font Awesome 6.4** — icons, via CDN
- **No stock photography** — every photo on the site is my own upload.

No installation, no build tools, no package manager required.

## Running locally

Open the file directly:

```bash
open index.html        # macOS
xdg-open index.html    # Linux
start index.html       # Windows
```

Or serve it locally so relative paths behave exactly like production:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Security

There is no server here, so the usual break-in routes — databases, logins, upload endpoints —
simply do not exist. The full policy, including how to report something, lives in
[`SECURITY.md`](SECURITY.md) and at <https://sarthakdev.com.np/.well-known/security.txt>.

What the code does on its own:

- **Content cannot become code.** Every value from `content.json` is escaped *and* every URL is
  scheme-checked, so a tampered content file can never smuggle in a `javascript:` link.
- **A Content-Security-Policy on every page**: only this origin's scripts and styles, fonts only
  from Google Fonts, frames only from Maps/YouTube/Vimeo, `object-src` and `base-uri` closed,
  forms limited to this origin and `mailto:`.
- **No referrer leakage** (Studio sends none at all) and **no framing**: each page escapes any
  iframe someone tries to wrap it in.
- **The Studio token** is AES-GCM ciphertext under a PBKDF2 key (210k rounds), RAM-only while
  unlocked, auto-locked on idle, wiped after repeated wrong passcodes.

What only the owner can do, once:

1. 2FA (app or passkey) on GitHub and on the email account behind it.
2. A **fine-grained token**: this repo only, `Contents: Read and write`, 90-day expiry.
3. Branch protection on `main` so a stolen token cannot rewrite history.
4. **Secret scanning + push protection** in Settings → Code security (free on public repos).
5. Registrar lock + 2FA on the domain, and DNS records exactly as GitHub Pages documents.

Pages **Enforce HTTPS** is on, so the site is only served over TLS.

## Deployment

The site deploys automatically via **GitHub Pages**:

- **Source:** `main` branch, repository root
- **Live URL:** <https://sarthaknepal547-cloud.github.io/sarthakdev/>

Any commit merged into `main` goes live within a minute or two. Nothing else to run or configure.

## Project structure

```
.
├── index.html                          # The entire site: markup, styles, and scripts
├── .nojekyll                           # Tells GitHub Pages to serve files as-is (no Jekyll)
├── LICENSE                             # MIT
├── README.md                           # You are here
├── docs/
│   └── MANAGING-THIS-REPO.md           # How I track work: issues, labels, milestones
└── .github/
    ├── ISSUE_TEMPLATE/
    │   ├── bug_report.yml              # Report something broken on the site
    │   ├── content_request.yml         # Add or change blog posts, gallery, hobbies, copy
    │   └── config.yml                  # Issue template chooser settings
    └── PULL_REQUEST_TEMPLATE.md        # Checklist shown when opening a PR
```

## How I manage this project

All work is tracked with GitHub issues, labels, and milestones — see
[docs/MANAGING-THIS-REPO.md](docs/MANAGING-THIS-REPO.md) for the workflow and label reference.

**Quick version:**

- 🐛 A bug found on the site → open a **Bug report** issue
- ✍️ A new blog post or gallery update → open a **Content request** issue
- 🎯 Things I want finished before sharing the site widely → attach to the **v1.0 Launch Ready** milestone
- 🔀 All changes go through a pull request into `main`, never a direct push

## License

[MIT](LICENSE) © 2025–2026 Sarthak Dev Nepal — the code is free to learn from and reuse.
Personal photos, writing, and content are mine; please don't republish them as your own.

## Contact

Use the contact form on the [live site](https://sarthaknepal547-cloud.github.io/sarthakdev/#contact),
or start a conversation in [Discussions](../../discussions).

---

## Editing the site (owner only) — Studio

**https://sarthakdev.com.np/admin.html** is *Studio*: a private, mobile-first editor.
Photos, songs, video clips, files, posts and all the text can be changed from a phone —
no laptop, no GitHub website, no Cloudflare.

Open the link **once** on the phone, paste a GitHub token, and then add the page to the
home screen (iPhone: Share → *Add to Home Screen*; Android: ⋮ → *Install app*). After that
it opens full screen like a native app, signed in, one tap away.

### What it does

- **Home** — connection status, counts, quick actions, install button.
- **Content** — every text field on the site: logo (image *or* letter) and name, contact
  details, hero copy, About paragraphs and facts, Writing posts, Study entries, hobbies,
  social links, footer.
- **Media** — photos (multi-select from the camera roll or the camera, resized to 1600 px
  WebP on the way up), songs (mp3 and friends, played inline on the site), video clips
  uploaded or pasted as a YouTube/Vimeo link, and downloadable files (a CV, a PDF).
- **Settings** — replace the token, default theme, viewer toggle, contact form on/off,
  editor theme, JSON backup, reload-from-server.

Every change is held as a draft until **Publish**, which commits `content.json` (and any
uploaded file) straight to the repository. GitHub Pages redeploys and the site is live in
about a minute. Uploads go to `assets/img`, `assets/media` and `assets/files`.

### One-time token setup

The token is the only credential, and it never leaves the phone's `localStorage`.

1. Open **github.com** in the phone browser, signed in as `sarthaknepal547-cloud`.
2. Avatar → **Settings** → **Developer settings** → **Personal access tokens** →
   **Fine-grained tokens** → **Generate new token**.
3. Name `studio`, expiry **1 year**.
4. Repository access → **Only select repositories** → `sarthakdev`.
5. Permissions → Repository permissions → **Contents: Read and write**.
6. Generate, copy the `github_pat_…` value, paste it into Studio.
7. Choose a **passcode** (6+ characters). Studio encrypts the token with it and never
   stores the token in readable form again.

When it expires, generate a new one and paste it in **Settings → Connection**.

### Security — what is and is not possible

A GitHub Pages site has no server, so **anyone can open `/admin.html` and read the code**.
That is a property of static hosting, not a mistake: the file is public, exactly like
`index.html`. Hiding it is pointless — the repository itself is public, which is another way
of reading the same file.

What is protected is the only thing that matters: **the ability to change anything**.

- **Publishing needs the token.** Without it, Studio is a dead form — a visitor who opens the
  page has no credential, no data, and no write access to the repository.
- **The token is never stored in readable form.** It is encrypted with **AES-256-GCM**, using
  a key stretched from your passcode with **PBKDF2, 210,000 rounds**. What sits in the
  phone's storage is ciphertext — no token, no usable key.
- **Studio locks itself.** After 3 minutes without a tap, or 20 seconds after you switch away
  from the app, the token is dropped from memory and the editor UI is cleared from the page.
- **Eight wrong passcodes wipe the vault**, so a phone someone else is holding cannot be
  brute-forced; you simply paste a fresh token afterwards.
- **Forgetting the passcode is recoverable** — the "Forgot passcode?" button wipes the
  encrypted blob and you start again with a new token. It can never leak the old one.
- **A strict CSP** (`connect-src` limited to `api.github.com`, no third-party scripts, no
  frames outside YouTube/Vimeo) makes script injection useless even if one existed.
- `robots.txt`, `noindex`, and a service worker that never caches the editor.

**Things you should still do:** keep the token's expiry at 90 days or a year and revoke old
tokens at <https://github.com/settings/tokens> whenever you replace one; never paste the
token into a link, a message, or another site; and if a phone is lost, revoke the token — the
encrypted blob on that device becomes worthless immediately.

**If you ever want a real login page** (an email + password prompt *before* the editor loads),
that needs a proxy in front of the site. Cloudflare Access does it free for up to 50 users,
but it means moving DNS to Cloudflare — the passcode lock above achieves the same protection
without handing the site to a third party.

### Limits worth knowing

- Images are converted to WebP (max 1600 px), so a full gallery stays small.
- Audio/video uploads are capped at **22 MB** each, files at **18 MB** — GitHub refuses
  files over 100 MB and a repo that never shrinks.
- Long video belongs on YouTube: paste the link instead of uploading.
- There is no server, so there is no password login. The token *is* the login, and it is
  stored only on the device it was pasted into.

### The unlisted game

`/arcade.html` is *SARTHAK — Bhaktapur Life 3D*: an open-world life sim set in Bhaktapur,
Nepal. It is deliberately **unlinked** from the site and `noindex`: the only way in is the URL.

It is a real 3D world, not a sprite map: Bhaktapur's brick lanes and carved windows, Durbar
Square with Nyatapola rising over five plinths, the potters' drying their clay in the square,
juju dhau shops, Siddha Pokhari with its ghats, and the old highway east to Kathmandu —
Durbar Square, Kasthamandap, Dharahara and the stupa — with the Himalaya on the skyline.
The valley floor rolls out of a heightfield into terraced fields and wooded hills, with three
layers of Himalayan ridgelines hazing into the sky behind them; the ground you walk on, the
camera and every ride all sample the same terrain. Three.js (MIT, `assets/game/three.min.js`)
draws it, and everything else is code: textures are generated on a canvas at load, models are
assembled from primitives, and sound is synthesised with WebAudio.

- **Move** with WASD or the thumbstick, **left click / PUNCH** to swing, **Space** to jump,
  **Shift** to run, **E** to interact (doors, counters, people), **F** to get on or off a ride,
  **R** to reload, **G** to draw or holster the pistol, **right click** to bring up the scope and
  zoom in, **Q** to call the crew, **M** for the map, **Esc** to pause.
- **The radar** sits bottom-left: hill shading and contour lines, the road, the squares and pond,
  golden landmark diamonds and every neighbour, animal and vehicle around you — turning with
  your heading, north marked on the rim.
- **Sarthak's house** is enterable. Inside: sleep, sweep, wash up, cook momos, water the tulsi,
  feed the dog and watch the VOD. Chores pay rupees and reset each morning.
- **Scooter, bicycle, car and a little aeroplane** — walk right up to one (the prompt only offers
  a ride from arm's length, so it never steals the door or the neighbour), then **F** to get on,
  **F** again to step off. Throttle, gears and a horn on top.
- **The pistol lives in his pocket** from the first minute — no counter to queue at. Aim through
  the round scope (right click), squeeze, and the cans at the range are still the best target.
- **Pistol** at the range — shoot the cans, reload, and try not to hit the neighbours.
- **The squad** idles at their home base in the square. **Q** calls them over and they follow
  Sarthak passively — they never start a fight, never touch a bystander. Punch someone and
  only *that* person becomes the target: a short, non-lethal brawl that ends when they are
  knocked out or back off. **Q** again sends the crew home and they stand down at once.
- **Local craft**: throw a pot at the wheel, ring the temple bell, buy juju dhau and momos.
- **People** everywhere: neighbours with their own errands, cows on the verge, dogs that follow
  you, chickens that scatter, scooters on the road and a paraglider over the hills. Everyone —
  Sarthak included — is built from rounded geometry (tapered limbs, sloping shoulders) rather
  than stacked boxes.
- **Day and night**: a full cycle with a moving sun, glowing windows, street lamps and stars.
- **Ten goals** with a live tracker, and an ending card with a finish code.

If a browser refuses a WebGL context (hardware acceleration off, remote desktop, a locked-down
webview), the game does not die: it falls back to a software renderer that draws the same scene
graph into a 2D canvas with a z-buffer at reduced resolution. It looks flatter, but everything
still plays. The pause menu labels it **SOFTWARE MODE**.

Art is drawn entirely in code — there are no image assets beyond `three.min.js`.
Voice lines use the device's own speech engine (`ne-NP` where installed); drop clips into
`assets/game/voice/` named `masu.mp3`, `momo.mp3`, `wow.mp3`, `bye.mp3`, `chore.mp3`,
`dance.mp3`, `gun.mp3` and the game plays those instead.

### Brand marks (the little picture in search results)

Search engines only draw a site's own icon when the page points at a **real, crawlable image
file** — a `data:` URI in `rel="icon"` is invisible to them, which is why the result used to
fall back to a grey globe. The mark is a square crop of Sarthak with his dog — the two of them
against the railing — boosted a little in contrast so it still reads at 16 px:

| File | Used for |
| --- | --- |
| `favicon.ico` | 16 / 32 / 48 / 64 — the fallback every crawler asks for at the domain root |
| `icon-48.png`, `icon-96.png`, `icon-144.png`, `icon-192.png`, `icon-512.png` | browsers, and Google's result icon (it wants at least 48 px, multiples of 48 preferred) |
| `apple-touch-icon.png` | 180 px full-bleed square for iOS home screens |
| `icon-studio-192.png`, `icon-studio-512.png` | the Studio app icon |
| `icon.svg`, `icon-studio.svg` | vector versions for anything that prefers them (`icon.svg` wraps the photo) |
| `content.json` → `site.logoUrl` | the header mark on the homepage uses the same photo |

To change the logo later, replace those files with your own square artwork (keep the names and
sizes) — no HTML edits needed. The crops come from `IMG_20260319_165026.jpg`; the square used is
x 0–500, y 300–800 of the original, then a slight colour, contrast and unsharp pass. Google re-reads the favicon on its next crawl of the homepage,
usually within days; Search Console's URL Inspection → *Request indexing* nudges it along.

### How it fits together

| File | Purpose |
| --- | --- |
| `index.html` | The whole site — styling and rendering, no content |
| `content.json` | All editable content |
| `admin.html` | Studio — the owner editor (token-gated, installable) |
| `admin.webmanifest` | Makes Studio installable on a home screen |
| `icon-studio.svg` | Home-screen icon for Studio |
| `assets/media/`, `assets/files/` | Songs, clips and downloads uploaded through Studio |
| `404.html` | Friendly not-found page |
| `assets/img/` | Photos and the logo, uploaded through Studio |

## Features

Beyond the six rooms, the site ships with:

- **Ambient music** — generated live with the Web Audio API (a soft pad plus
  random pentatonic bells). No audio files, nothing to host.
- **Command palette** — `⌘K` / `Ctrl+K` to search posts, jump to rooms, switch
  theme, change accent colour, toggle data saver, take a photo.
- **Visitors choose their accent** — six colours, remembered per browser.
- **Camera** — take a photo in the Photos room with five filters, then download,
  share, or keep it in a local strip.
- **Three soundscapes** — Bells, Night and Rain, all synthesised in the browser
  (the rain is filtered noise). Pick one from the command palette.
- **Read time + reading progress bar** on every post.
- **Post to post navigation** — Previous / Next buttons at the end of an article,
  with a `3 / 7` counter, so you never have to close and reopen.
- **Reading list** — tap the star on any post to pin it; saved posts appear as
  chips at the top of the Writing room and are remembered per browser.
- **Photo lightbox extras** — image counter, download button, tap to zoom, and
  swipe left/right on a phone.
- **Share** any room via the native share sheet, or copy the link.
- **Save contact** — downloads a `.vcf` card.
- **Surprise me** — jump to a random room from the palette.
- **Follow the system theme** — one palette action tracks `prefers-color-scheme`.
- **Data saver** — disables particles, spotlight and blur for slow connections.
- **Installable** — web app manifest plus a service worker, so it opens offline
  and can be added to a home screen, with long-press shortcuts to Photos,
  Writing and Contact.
- **Keyboard** — `1`–`6` open rooms, `M` music, `T` theme, `?` shortcut sheet,
  `Esc` steps back, `⌘K` opens search.

### Navigation that respects the back button

Every full-screen view — a room, an article, a photo, the camera — pushes one
history entry. On a phone, the back gesture closes that view and returns you to
exactly where you were (article → room → hub) instead of leaving the site, and
the address bar keeps up (`#/writing`) so links stay shareable.

### The one thing that needs a server

Visitor photos are **not** published to the site. A static GitHub Pages site has
nowhere to store an upload, so snapshots stay in the visitor's own browser.
Making them public needs object storage and an upload endpoint (Cloudflare R2
plus a small Worker, both on the free tier) — that's a separate piece of work.
