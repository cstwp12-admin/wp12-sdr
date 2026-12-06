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
| 4. One-month review | Fri 11 Dec 2026 | Feedback gathered on 1.4 (each team is asked three short questions beforehand); what the RFI tab and the map in 1.5 should show first | Priorities for 1.5 agreed |

## How feedback is handled

| Priority | Meaning | Dealt with |
|---|---|---|
| Must fix | Stops a report being made, loses data, or prints wrong information (chainage, BQ, RFI) | Within 1–2 days, as 1.3.1, 1.3.2 … |
| Should fix | Slows people down or confuses them, but there is a way round it | In the next 1.3.x or in 1.4 |
| Later | A new feature or a nice-to-have | Added to the list below |

## Version 1.4: activity list, favourites, maps

**Version 1.4.0** (Dec 2026) is the first feature release after go-live. The five new report options are off until a person chooses them. Photo pages now fit the photos, and captioned photos have the caption below the photo by default:

| Change | What it gives |
|---|---|
| Revised activity list | 245 activities (193 before), checked against the BQ and the construction drawings. Stages that one BQ item lumps together are now separate: pipe culvert lean concrete, BRC A6 and bedding concreting (DR-DET-009); box culvert base, walls and top slab; culvert inlet and outlet; R&R; pile embankment; soil nailing and horizontal drains; reinforced soil wall (5 stages) and rock toe; bored piling (boring, casing, cage, concreting, cut-off); abutment, bearing plinth, pier and crosshead; precast beam casting and stressing; deck; reno mattress and gabion; street lighting. Site stages the BQ does not itemise are added too (the giant segmental box culvert C19 cast in situ, abutment backfill, compaction trial). A new *Maintenance (Bill 4)* group. Existing activities keep their IDs, so old photos and Register lines stay correct |
| Favourite activities | Tap ☆ beside an activity; *★ Favourites* opens first in the activity list |
| Bridges | Start and end chainage of each bridge from the GA drawings; a photo whose chainage is on a bridge offers to set it as the structure, so that bridge's BQ items print. The fourth bridge is *Sg. Taringai / Mandawang* |
| Google Earth (KML) | From the report screen and the Register: a pin for each photo (GPS position, or its chainage on the centreline) with the centreline and bridges |
| Coverage | Register → *Coverage*: the alignment in 200 m boxes, with the number of photos in each for the dates and team chosen, and the longest stretch without a photo |
| Report type and subject (optional) | *Daily progress*, *Inspection*, *Site observation* or *Site visit*, plus a subject (e.g. *Bored piling at B3*), in the PDF title and file name (Setup → Optional features) |
| Cover page (optional) | A first page with the preparer, key figures, a contents list, the activities, a Prepared by line and the report record QR code (no signature boxes) |
| Map of photo locations in the PDF (optional) | Page 1 shows a key map of the alignment and a map of the stretch photographed, with the ROW after LAP Tambahan 2, bridges, culverts and numbered photo dots; optionally a small 400 m map in each photo's caption box. The map and the line diagram are separate ticks: either one, or both |
| Photo mark-up and crop | Crop, and draw an arrow, a circle or a short note on a photo to point at the defect or item; the original is kept so it can be undone |
| Register filters and weekly summary | Filter the Register by chainage range, zone, activity group or status, and make a one-page weekly summary PDF |
| Photo pages fitted to the photos | *1 per page* added; one photo gets the whole page, two photos at 4 per page use 2 per page, two upright photos sit side by side; photos are never trimmed. The small map sits in the caption box (1 and 2 per page) and never covers a photo |
| Map background and links (optional) | *Streets (OpenStreetMap)* under the page-1 maps and the small maps when online; a *Google Maps* link on each photo's location |
| Captioned photos | Caption below the photo by default; *On the photo* is a short band of at most 5 lines |
| GitHub check | The published app is checked after every upload |

## Version 1.5: the new main screen and the map on the phone

The larger changes wait until people are settled with 1.4, so they can be tried on a stable app:

| Feature | What it gives |
|---|---|
| New main screen with tabs | *Report*, *RFI*, *Register* and *Map* tabs at the bottom of the screen, so each job has its own place. The classic layout stays available in Setup while people get used to it |
| RFI tab | Everything about inspections in one place: Today's RFIs, the RFI inspection list, request tickets and the RFI photo records |
| Map on the phone | Photos as dots on the drawn alignment with the ROW and bridges; the nearest structure on the GPS chip; a warning when a photo's position is outside the ROW |
| Map background that works offline | Rivers, villages and existing roads taken once from OpenStreetMap data and built into the app, for the phone map and the PDF maps, with no signal needed |
| Camera direction | Which way the camera faced, from the phone's compass when the photo is taken in the app: an arrow on the maps and *facing NE* in the caption |
| PDF library update | jsPDF and pdf.js updated (moved from 1.4), with every PDF layout drawn and compared before and after |

## Later

Features are added only when users ask for them.

| Feature | What it gives |
|---|---|
| Alignment diagram: zoomed detail, preview and colours by status | A zoomed strip of the day's chainage range; a small preview on the report screen; *Rectification required* in red, *Inspected* in green |
| Photo log layout | Photo left, caption table right, 3 per page (*1 per page* came in 1.4.0) |
| Shared team register (Google Sheet) | One register for all reports, without collecting CSVs by hand |
| Compile a period report from several people | One weekly or monthly report from the daily ZIPs (*report_data.json*) of a team |
| Site observation memo | Turns selected photos into a site memo draft with photo attachments |
| Photo map by chainage | Photos for a period on a strip map or map view |
| First-run setup | Three short steps the first time the app opens: team, name and initials, caption language |
| Weather by period | Optional time periods beside AM / PM, e.g. *08–10 Fine · 11–14 Heavy rain* |
| Level / layer as its own field | Filter the register by berm level or layer |
| Video post | A short video with its caption as the message and a title card |
| Scan a document: better page finding | Better detection on paper that is the same colour as the table |
| Other work packages | A choice of project setups (WP12, WP13, …) from one app |
