# Setup — free AI clipping pipeline (Nepal time, Gemini free tier)

Everything in this folder is ready to push. It is the open-source pipeline from
`lebatieshameel23/clipchannel01` (public), adapted for this account:

- timezone `Asia/Kathmandu`, three posting slots a day
- Gemini free tier first, with a **model fallback list** so a retired model id does
  not sink the run (see `llm.py`, proven in `test_model_fallback.py`)
- `sources.yaml` carries a ready-to-uncomment block for your own channel

## 0. What it does, every day, for $0

```
new videos at your sources
  -> audio + transcript (YouTube captions, else faster-whisper on the runner)
  -> Gemini reads the transcript, picks the strongest 20–50 s hook
  -> ffmpeg cuts it to 1080x1920 with word-highlighted captions, a hook title and a credit
  -> queued at 3 slots a day, uploaded to YouTube (optional), clips kept as artifacts
```

## 1. Create the repository

Public repo (public = unlimited standard Actions minutes; private gets a small monthly cap).
Name suggestion: `clipchannel01`.

Then you need this machine to be allowed to write to it — see the note at the bottom.

## 2. Push this folder

```bash
cd clip-pipeline
git init -b main
git add -A
git commit -m "Free AI clipping pipeline"
git remote add origin https://github.com/<your-account>/clipchannel01.git
git push -u origin main
```

## 3. Add the one secret that matters

Repo → **Settings → Secrets and variables → Actions → New repository secret**

| Name | Where to get it (free, no card) |
| --- | --- |
| `GEMINI_API_KEY` | <https://aistudio.google.com/apikey> → *Create API key*. Free tier, no billing account. |

Optional free backups — only if you want them:

| Name | Where |
| --- | --- |
| `GROQ_API_KEY` | <https://console.groq.com/keys> |
| `OPENROUTER_API_KEY` | <https://openrouter.ai/keys> |
| `YTDLP_COOKIES` | contents of a `cookies.txt` from a **throwaway** Google account, only if YouTube blocks the runner ("Sign in to confirm you're not a bot") |

Uploading to YouTube also needs `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` — see
`YOUTUBE_LOGIN.md`. **Not needed** if you only want rendered clips in the run's artifacts; set
`upload.enabled: false` in `config.yaml` and skip the whole OAuth dance.

## 4. Let the workflow commit its own state

Repo → **Settings → Actions → General → Workflow permissions** → **Read and write** → Save.

Without this the queue/history commit at the end of the run fails (harmless, but noisy).

## 5. Turn the workflow on and run it once

- **Actions** tab → if it says workflows are disabled, click *I understand, enable them*.
- Left column → **Daily clips** → **Run workflow** (branch `main`) → *Run workflow*.
- Watch the log: the first run downloads yt-dlp, fetches captions, calls Gemini, renders.
- The rendered `.mp4`s land in the run's **Artifacts → clips** (kept 14 days) and, once the
  queue exists, in `content/queue/` in the repo.

After that it runs by itself: `0 3 * * *` UTC = **08:45 Nepal time**, scheduling that day's three
slots (09:00, 14:00, 19:30 NPT by default).

## 6. Change the source videos

Edit `sources.yaml` → `sources:` list. Each entry **must** state who allowed clipping and where
that is written down; the pipeline refuses entries without it.

```yaml
sources:
  - name: "My channel"
    url: "https://www.youtube.com/@yourhandle/videos"   # channel, playlist or one video
    permission: own            # own | creator_approved | campaign | cc_by | public_domain
    proof: "my own channel"    # link, message date, campaign URL…
    layout: blur_fit           # blur_fit | fill | split
    category: "24"
    credit_text: "Source: @yourhandle"
```

- `layout: fill` crops to vertical — use `focus_x: 0.3` to slide the crop.
- `layout: split` puts a facecam on top; give `facecam: [x, y, w, h]` as fractions.
- Your own files, when running locally: `path: "inbox/*.mp4"`.
- Keep the shipped **NASA** entry (public domain) or delete it.

Other dials in `config.yaml`: `discovery.max_videos_per_run` (lower it if you hit rate limits),
`highlights.min_score` (7.0 → 8.0 is pickier), `highlights.banned_phrases`, `upload.enabled`.

## 7. Honest limits

- YouTube frequently blocks cloud IPs for *downloads*; captions usually still work. If a source
  fails, add `YTDLP_COOKIES` or run the project on your own machine.
- Free Gemini quotas change without notice. The client paces itself, fails over between keys, and
  falls back to a loudness heuristic if every provider is rate limited (weaker but not fatal).
- Model ids get retired. `GEMINI_MODELS` in `config.yaml` is a list for exactly that reason.
- **Rights:** only clip what you own or what the owner/campaign allows, and keep the captions and
  hook titles — they are what make a clip transformative rather than a re-upload. YouTube enforces
  reused content at channel level.
