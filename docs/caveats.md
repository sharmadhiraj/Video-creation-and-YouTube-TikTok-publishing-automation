# Caveats and things to consider

## Platform rules and account risk
- **Terms of service.** Driving a website's UI instead of its official API is usually against its terms. Accounts can be limited
  or banned. Use a dedicated account, never one you cannot lose.
- **Official API alternative.** YouTube has an upload API. It is stricter: new API projects often need an audit before public
  uploads, and the default quota allows only a handful of uploads a day. Browser automation exists because those limits hurt.
- **Monetization.** Platforms demote or demonetize mass-produced, repetitive, low-effort content. Vary formats, add real value,
  and check the current policy before building a business on it.
- **Disclosure.** Some platforms require you to label AI-generated or synthetic content.

## Rights to what you publish
- **Music** is the biggest risk. Use tracks you are licensed to reuse (royalty-free libraries, your own, platform audio libraries).
  Automatic claims can mute or block a video.
- **Footage and images:** read the licence of every source. "Free" often forbids reselling the files or implying endorsement.
- **Text:** facts and short quotes are usually fine with attribution, but scraped databases and sites have their own terms.
- Respect `robots.txt`, rate limits and API terms when fetching content. Cache results instead of re-fetching.

## Login and bot detection
- Google may show captchas, 2-step verification or "verify it's you" on a new server or IP. Log in once, look at the saved
  screenshot or recording, and solve it. Cloud/datacenter IPs trigger this more than home IPs.
- Browser cookies are tied to the machine and OS keyring: copying a profile from your laptop to a server usually does not carry the
  session. Log in on the server.
- Never use your main Google account. Use an **app password** for sending email, not the account password.
- Keep `.env` out of git and `chmod 600` on the server. Keep logs free of secrets: they get emailed.

## Fragility
- **Selectors rot.** Upload UIs change without notice. Prefer `aria-label`, `name` and `test-id` attributes over generated class
  names, make optional steps optional, and expect to fix something every few months.
- **English UI only.** Selectors that use visible text or labels break in other languages. Force `--lang=en-US`.
- **Timeouts.** Platform-side processing (checks, encoding) can take minutes. Size waits to the step and log each stage.
- **Overlapping runs.** If one run outlasts the schedule, you get two Chromes on one profile. Use `Type=oneshot` and a timeout.
- **Stale locks.** A crashed Chrome leaves `SingletonLock` files in the profile. Delete them before launch.
- **Tools drift.** Pin versions. Downloaders and scrapers break often and need updating.

## Server and ops
- Chrome as root needs `--no-sandbox`. Prefer a dedicated user if you can.
- A 1080x1920 H.264 encode with a slow preset is CPU heavy. A 2 vCPU server is slow but works. Watch disk growth from downloads,
  logs and recordings.
- Recordings can exceed email size limits (about 25 MB). Skip or compress the attachment.
- Time zones: schedule in UTC, and put UTC dates in titles so they do not depend on the server clock settings.
- Test with a "build only" mode that never publishes. Publishing is public and cannot be undone by the script.

## Quality
- Fully automatic content tends to look generic. Curate the source, vary footage, and review analytics before scaling up.
