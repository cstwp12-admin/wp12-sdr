# Roadmap

Plan for the WP12 Site Photo Report after the pilot: the stable release, the rollout to all CST, WPC and SOR site staff, and what comes next. Dates are targets and may move; changes are noted in the [change log](CHANGELOG.md).

## Where we are: version 1.3, the stable release

The pilot ran from 12 October to 13 November 2026 on versions 1.2.3 to 1.2.8 and was judged successful ([the pilot in numbers](posts/2026-11-13-pilot-results.md)). Version 1.3.0 closes it:

- the features tried during the pilot are part of the app; the *Experimental* labels are gone, and Setup → **Optional features** hides the ones a person does not use;
- tidier screens: one line per tagged photo (**Done** on each card), progress, drawings and remarks under **More**, Report details as one line once filled in, the phone's **Back** button closes the open screen, Preview / Save PDF / Save & share at the bottom of the report screen, the screen theme in Setup → Screen;
- no change to stored data: drafts, photos, the Register, RFI lists and request tickets made in earlier versions carry over (checked by an upgrade test from 1.2.8).

From 1.3.0 the app is maintained as a stable release: fixes come as 1.3.1, 1.3.2 …; new features wait for 1.4.

**Version 1.3.1** (15 Nov 2026) answers the first requests after the pilot: report from selected photos, open a past report again to correct it (same ref. no., *Rev. 2*; reports kept on the phone for 30 days), back up and restore everything to one file, rotate a photo, and a GPS overhaul (a GPS chip on the main screen, chainage filled in only for a ±30 m fix, a GPS test screen, *Use my location now*, date and GPS written into saved photos). Details: [Version 1.3.1](posts/2026-11-15-version-1-3-1.md).

**Version 1.3.2** (1 Dec 2026) is a safety and maintenance update with no new screens: Save & share no longer gets stuck on *Saving a copy…* on Android, iPhone users are asked to add the app to the Home Screen (so the phone does not clear its data), the app warns when its space runs low or a photo's picture has gone missing (and brings its tags back when the photo is added again), a year-end backup reminder, an error list on the phone that *Send feedback* carries, messages that no longer cover buttons, and larger buttons. Behind the scenes: one command runs every check, GitHub checks the published app after each upload, and the libraries inside the app were reviewed. Details: [Version 1.3.2](posts/2026-11-29-version-1-3-2.md).

## Rollout, Nov – Dec 2026

| Phase | When | What happens | Moves on when |
|---|---|---|---|
| 1. Pilot | 12 Oct – 13 Nov (done) | 169 reports with 552 photos from 8 CST and 7 WPC users, and 31 RFIs with photo records; fixes released as 1.2.4 to 1.2.8. Results: [The pilot in numbers](posts/2026-11-13-pilot-results.md) | Pilot judged successful |
| 2. Stable release | Nov 2026 | 1.3.0 checked on an Android phone, an iPhone and a laptop (Save PDF, Save & share, Preview offline, Scan, an RFI photo record, the Back button), then published | All checks done on the three devices |
| 3. Full use | After 1.3.0 is published | All CST, WPC and SOR site staff use the app. Short briefing for each team with the one-page guide | Each team has made reports for a week |
| 4. One-month review | Fri 11 Dec 2026 | Feedback gathered (each team is asked three short questions beforehand); the teams choose what goes into 1.4 from the list below | List agreed |

## How feedback is handled

| Priority | Meaning | Dealt with |
|---|---|---|
| Must fix | Stops a report being made, loses data, or prints wrong information (chainage, BQ, RFI) | Within 1–2 days, as 1.3.1, 1.3.2 … |
| Should fix | Slows people down or confuses them, but there is a way round it | In the next 1.3.x or in 1.4 |
| Later | A new feature or a nice-to-have | Added to the list below |

## Version 1.4: chosen at the one-month review

Version 1.4 is the first feature release after go-live. What goes in is chosen with the teams at the review on 11 December, from the list below and from what users ask for. Each feature is built behind a switch, tried with a few users first, and only then made the default. Pictures of each are in the post [What's coming in version 1.4](posts/2026-11-12-whats-next-1-4.md).

| Candidate | What it gives |
|---|---|
| Favourite activities | The activities a person uses most sit at the top of the activity list |
| Report type and subject | *Daily progress*, *Inspection*, *Site observation* or *Site visit*, plus an optional subject (e.g. *Bored piling*), in the PDF title and file name |
| Register filters and weekly summary | Filter the Register by chainage range, zone, activity or status, and make a one-page weekly summary |
| First-run setup | Three short steps the first time the app opens: team, name and initials, caption language |
| Photo mark-up and crop | Crop, and draw an arrow, a circle or a short note on a photo, to point at the defect or item (rotate came early, in 1.3.1) |
| Cover page (optional) | A first page with the preparer, a contents list, a summary and the report record QR code |

Maintenance in 1.4: the PDF library (jsPDF) is updated to its current version, with every PDF layout drawn and compared before and after (see the library review in DEVELOPING.md).

## Version 1.5: the new main screen

The larger change waits until people are settled with 1.4, so it can be tried on a stable app:

| Feature | What it gives |
|---|---|
| New main screen with tabs | *Report*, *RFI* and *Register* tabs at the bottom of the screen, so each job has its own place. The classic layout stays available in Setup while people get used to it |
| RFI tab | Everything about inspections in one place: Today's RFIs, the RFI inspection list, request tickets and the RFI photo records |

## Later

Features are added only when users ask for them.

| Feature | What it gives |
|---|---|
| Alignment diagram: zoomed detail, preview and colours by status | A zoomed strip of the day's chainage range; a small preview on the report screen; *Rectification required* in red, *Inspected* in green |
| More photo layouts | *1 per page* for defects and close-ups, and a *photo log* layout (photo left, caption table right, 3 per page) |
| Shared team register (Google Sheet) | One register for all reports, without collecting CSVs by hand |
| Compile a period report from several people | One weekly or monthly report from the daily ZIPs (*report_data.json*) of a team |
| Site observation memo | Turns selected photos into a site memo draft with photo attachments |
| Photo map by chainage | Photos for a period on a strip map or map view |
| Weather by period | Optional time periods beside AM / PM, e.g. *08–10 Fine · 11–14 Heavy rain* |
| Level / layer as its own field | Filter the register by berm level or layer |
| Video post | A short video with its caption as the message and a title card |
| Scan a document: better page finding | Better detection on paper that is the same colour as the table |
| Other work packages | A choice of project setups (WP12, WP13, …) from one app |
