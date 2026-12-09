# Automated short-video channel: build your own

A practical guide, with copy-and-adapt Python snippets, to a channel that **creates and posts short videos by itself**:
text becomes a 1080x1920 video, a real Chrome uploads it to YouTube Shorts (or TikTok), and a server timer repeats it.

<p align="center"><img src="docs/assets/pipeline.svg" alt="Pipeline: text, footage and music are rendered, published with a browser, and reported, all on a timer" width="100%"></p>

The topic does not matter. Swap the text source and the same pipeline makes facts, tips, jokes, news or quotes.

<img src="docs/assets/sample-frame.png" alt="Sample frame: a fact in large text over footage" width="180" align="right">

## What you can learn here

| You want to know...                                    | Read                                                                                   |
|--------------------------------------------------------|----------------------------------------------------------------------------------------|
| How content becomes a finished video automatically     | [How it works, section 1](docs/how-it-works.md#1-how-content-is-created-automatically) |
| How Chrome is launched and driven on a headless server | [Section 2](docs/how-it-works.md#2-how-chrome-is-launched-on-a-server)                 |
| How Google login works without typing it every run     | [Section 3](docs/how-it-works.md#3-how-google-login-works)                             |
| How the upload form is filled and the video posted     | [Section 4](docs/how-it-works.md#4-how-the-video-is-posted)                            |
| How to run it on a schedule and get a report           | [Section 5](docs/how-it-works.md#5-scheduling-and-reporting)                           |
| What can go wrong, and what to check first             | [Caveats](docs/caveats.md)                                                             |

## Snippets

Small, independent files. Copy what you need.

| File                                                            | Does                                                                               |
|-----------------------------------------------------------------|------------------------------------------------------------------------------------|
| [`content_source.py`](snippets/content_source.py)               | The one custom part: next `{text, credit}` item, no repeats, title and description |
| [`text_overlay.py`](snippets/text_overlay.py)                   | Auto-sized, wrapped text on a transparent 9:16 PNG                                 |
| [`media_source.py`](snippets/media_source.py)                   | Pick or download footage and music                                                 |
| [`compose_video.py`](snippets/compose_video.py)                 | Crop, loop, mix and encode with MoviePy                                            |
| [`chrome_session.py`](snippets/chrome_session.py)               | Chrome + Xvfb + screen recording + Selenium attach                                 |
| [`google_login.py`](snippets/google_login.py)                   | Sign a persistent profile into Google                                              |
| [`selenium_helpers.py`](snippets/selenium_helpers.py)           | Waits, paste-into-editor, safe optional steps                                      |
| [`youtube_studio_upload.py`](snippets/youtube_studio_upload.py) | Upload flow sketch (selectors will drift)                                          |
| [`fetch_with_retry.py`](snippets/fetch_with_retry.py)           | Polite HTTP with retry and rate-limit backoff                                      |
| [`systemd/`](snippets/systemd)                                  | Timer + service with an always-sent report                                         |

## Quick start

```
git clone https://github.com/sharmadhiraj/Video-creation-and-YouTube-TikTok-publishing-automation
cd Video-creation-and-YouTube-TikTok-publishing-automation
pip install -r snippets/requirements.txt          # also needs ffmpeg
python snippets/text_overlay.py                 # writes overlay.png (uses assets/font.ttf)
```

Build the video locally first, upload by hand once, then automate the upload. The order is in
[Build order that works](docs/how-it-works.md#build-order-that-works).

## Before you build

Read the [caveats](docs/caveats.md). The big ones: platform terms and account risk, music and footage rights, Google bot
checks on new servers, and upload pages that change without notice.

## Example channels

Channels run with this approach:

* **YouTube:** [Hourly Motivation Bits](https://www.youtube.com/@HourlyMotivationBits/shorts)
* **TikTok:** [Hourly Motivation Bits](https://www.tiktok.com/@hourlymotivationbits)

<hr>

Though I'm a mobile app developer by profession, I love exploring different languages and stacks, especially automation
tools
and extensions. Feel free to [connect](https://www.linkedin.com/in/dhiraj-sharma-84b7ba138/) for feedback or discussion.
