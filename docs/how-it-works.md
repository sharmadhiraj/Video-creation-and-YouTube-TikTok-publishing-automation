# How it works

One run turns a piece of text into a finished vertical video and posts it, with no human involved. The pipeline has five
mechanisms. Each links to a snippet you can copy and adapt.

```
item (text + credit)  ->  render overlay  ->  compose video  ->  drive Chrome to upload  ->  report
        ^ only part that is specific to your channel                          ^ on a timer
```

## 1. How content is created automatically

Treat every video as one **item**: `{"text": "...", "credit": "..."}`. Everything downstream only needs those two strings,
so the source can be anything: a JSON list you curated, a public dataset, an API, a scraper, a spreadsheet, an LLM.
[`content_source.py`](../snippets/content_source.py) shows the contract and a no-repeat picker.

Then three steps turn the item into pixels and sound:

| Step | What happens | Snippet |
|---|---|---|
| Overlay | Pick a font size from the text length, wrap words to the safe width, draw on a transparent 1080x1920 PNG with a dim layer so any footage stays readable | [`text_overlay.py`](../snippets/text_overlay.py) |
| Media | Pick a random background video and music track (local folder or downloaded from any source you have rights to) | [`media_source.py`](../snippets/media_source.py), [`fetch_with_retry.py`](../snippets/fetch_with_retry.py) |
| Compose | Choose a duration from reading speed, crop footage to 9:16, loop it with a crossfade if too short, take a random slice if long, add quiet music with fades, burn in the overlay, encode H.264 + AAC | [`compose_video.py`](../snippets/compose_video.py) |

Randomness (random item, random footage slice, random track) is what keeps unattended output from looking identical.
Cache downloaded media on disk and fetch again only when the cache is empty.

## 2. How Chrome is launched on a server

Selenium does not start the browser. Your code starts a normal Chrome process and Selenium **attaches** to it:

1. Start a virtual screen (Xvfb via PyVirtualDisplay) so Chrome has a display on a machine without one.
2. Start `ffmpeg -f x11grab` on that display to record everything. When a run fails at 3 a.m., the recording shows why.
3. Pick a free local port and start Chrome with `--remote-debugging-port=<port>` and a fixed `--user-data-dir` (the profile).
4. Attach Selenium with the `debuggerAddress` option. Selenium Manager downloads a matching chromedriver.
5. On shutdown: quit the driver, terminate Chrome, terminate ffmpeg (SIGTERM lets it finalize the file), stop the display.

Why this shape: a real Chrome with a persistent profile keeps your cookies between runs and looks far more like a person than a
fresh automated browser. See [`chrome_session.py`](../snippets/chrome_session.py). On a Mac the same code works without
steps 1 and 2: you watch the real window.

## 3. How Google login works

The profile directory stores the session, so login is a one-time cost:

1. Open `myaccount.google.com`. If the URL stays there, you are signed in. Done, this is every run after the first.
2. If not, go to `accounts.google.com`, type the email, press Enter, type the password, press Enter.
3. Wait up to ~30 s for `myaccount.google.com`. If it never arrives, save a screenshot. Captchas, 2-step verification and
   "verify it's you" pages need a human the first time (see caveats).

Credentials come from a git-ignored `.env`, never from code. See [`google_login.py`](../snippets/google_login.py).
Sites with "Continue with Google" (TikTok, many others) open a popup: switch to the new window handle, click your
account, click Continue, switch back.

## 4. How the video is posted

Upload pages are driven like a very patient person. The reliable pattern:

- **File chooser:** never click it. Find `input[type="file"]` and `send_keys(absolute_path)`.
- **Wait for state, not time:** wait for an element or progress label ("Upload", "Checks") with a timeout sized to the step.
- **Text fields:** rich editors drop `send_keys` text. Fire a synthetic `paste` event instead, and fall back to typing char by char.
- **Optional steps** (category, related video) run inside `run_safe`: a failure is logged and the upload continues.
- **Finish:** click Publish, then read the resulting share link to confirm it worked.

See [`selenium_helpers.py`](../snippets/selenium_helpers.py) and [`youtube_studio_upload.py`](../snippets/youtube_studio_upload.py).
The same ideas apply to any site with an upload form.

## 5. Scheduling and reporting

- A systemd **timer** starts a oneshot **service**: one run, one log file, a 1 hour timeout.
- `ExecStopPost` runs a report script even when the job fails: email the log and the screen recording (skip the attachment if
  it is too large for your mail provider).
- Exit non-zero when a publish step fails so `systemctl`/monitoring can see it.

Units: [`snippets/systemd/`](../snippets/systemd/).

## Build order that works

1. Get the text -> overlay -> video part producing a good file locally. Watch it.
2. Upload that file by hand once, noting every click.
3. Script the upload on your own machine with a visible Chrome and a persistent profile.
4. Move it to a server with Xvfb + recording. Fix what the recording shows.
5. Add the timer and the report email. Leave it alone for a week and read the reports.
