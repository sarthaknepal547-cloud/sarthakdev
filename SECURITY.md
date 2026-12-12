# Security

This is a **static site**. GitHub Pages hands out files; there is no server, no database, no
login for visitors, and nothing on the host that can be "broken into" in the usual sense. That
removes most of the ways a website gets hacked. What is left is a short list, and this page is
the answer to all of it.

Canonical copy: <https://sarthakdev.com.np/SECURITY.md> · Machine-readable:
<https://sarthakdev.com.np/.well-known/security.txt>

## Reporting something

Email **sarthaknepal547@gmail.com** with the URL, what you did, and what happened. Please do not
run automated scanners against the site, do not attempt to access the Studio editor, and give me
a reasonable window to fix things before publishing. Good-faith reports get a thank-you here.

## What is hardened, in the code

| Area | What is in place |
| --- | --- |
| Content is data, not code | Every value from `content.json` is HTML-escaped **and** every URL is scheme-checked (`safeUrl`/`safeMap` in `index.html`). `javascript:`, `vbscript:`, `data:`, `blob:` and `file:` links are dropped rather than rendered, so a tampered content file cannot turn into a script. |
| Content-Security-Policy | Every page sets a CSP: scripts and styles only from this origin, fonts only from Google Fonts, frames only from Google Maps / YouTube / Vimeo, `object-src 'none'`, `base-uri 'none'`, `form-action` limited. A third-party script cannot be injected and a `<base>` hijack is blocked. |
| Referrer leakage | `strict-origin-when-cross-origin` everywhere; **Studio sends no referrer at all**, so the editor URL never leaks to another site. |
| Clickjacking | Each page refuses to stay inside someone else's frame. |
| Studio token | The GitHub token is **never stored in plaintext**: it lives in RAM only and on disk only as AES-GCM ciphertext under a PBKDF2-SHA-256 key (210,000 rounds). It is wiped when the tab locks (3 idle minutes or on demand), and the old plaintext slot is deleted on sight. A failed-passcode counter raises the cost of guessing. |
| Editor exposure | `admin.html` is `noindex, nofollow`, disallowed in `robots.txt`, and its service-worker path is network-only so a stale copy can never serve an old token flow. |
| Third parties | Only Google Fonts and, when a video or the map is shown, Google Maps / YouTube / Vimeo frames. Everything else — three.js, icons, images, sounds — is served from this origin. |
| Transport | GitHub Pages **Enforce HTTPS** is on, so the site is only served over TLS and `http://` redirects to `https://`. |
| Delivery | The service worker caches only this origin's own files and deletes old caches on activation. |
| No secrets in the repo | No token, key or password is committed; the working tree is checked before every release. |

## What only the owner can do (do these once)

1. **Two-factor authentication on GitHub** — Settings → Password and authentication. Use an
   authenticator app or a passkey, not SMS. Also turn on 2FA for the email address on the
   account: whoever owns the email can reset the account.
2. **A fine-grained token for the Studio** — GitHub → Settings → Developer settings →
   Personal access tokens → *Fine-grained*. Scope it to **only this repository**, give it
   **Contents: Read and write** and nothing else, and set a **90-day expiry**. Paste a new one
   into the Studio when the old one expires.
3. **A long passphrase in the Studio** — it is the only thing standing between someone with your
   unlocked browser and the repo. Six characters is the floor; a sentence is better.
4. **Branch protection on `main`** — Settings → Branches → protect `main`, require a pull
   request. It stops a stolen token from force-pushing over history.
5. **Code security** — Settings → Code security: turn on **Secret scanning** and
   **Push protection** (free on public repos) so a leaked token is caught before it lands.
6. **Lock the domain** — registrar account with 2FA and *registrar lock*, and make sure the
   DNS records are the ones GitHub Pages documents. A hijacked domain defeats every measure on
   this page.
7. **Keep the repo public or private deliberately.** It is public today, which is fine — there
   are no secrets in it — but anything personal you would not want indexed belongs in the
   Studio's content, not in the code.

## What no static site can promise

Nobody can honestly promise "unhackable". The things that would still hurt are outside the
files in this repo: a phishing clone on another domain, a stolen GitHub or registrar account, a
malicious browser extension reading the Studio while it is unlocked, or a flaw in the browser
itself. The defences above are chosen so that any single one of those has to be defeated *and*
the passphrase *and* the token scope, rather than one password opening everything.

## Thanks

Reports that led to a fix are credited here. (Nothing yet.)
