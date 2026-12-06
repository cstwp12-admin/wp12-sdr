# Maintainer handbook

For whoever looks after the app. Users only need the [user guide](GUIDE.md). The rules for changing the code (version numbers, stored data, what must not change) are in `CLAUDE.md` in the source folder; Claude reads that file at the start of every session.

## The two folders

| Folder | What it is | Who changes it |
|---|---|---|
| **Source** (`WP12_SDR_repo` on the owner's computer) | Everything: the app code in `src/`, the checks in `tests/`, the build tools in `tools/`, and the published files they make | Changed only through Claude (or another assistant) |
| **Upload** (`WP12_SDR_App`) | Only the published files: `index.html`, `sw.js`, `manifest.webmanifest`, `setup.json`, the icons and helper scripts, `docs/`, `posts/`, `guide/`, the `.md` documents and `.github/` | Uploaded to GitHub as it is |

`index.html` is built from `src/` by `tools/build.py`. Never edit `index.html`, `sw.js` or `docs/` by hand: the next build overwrites them.

Each release is also kept as a copy in `_releases\v1.x.x` with its texts (commit message, WhatsApp message, update card, phone check list).

## Releasing a new version

1. **Checks pass.** In the source folder: `python tools/check.py <previous release folder>`, for example `python tools/check.py ../_releases/v1.3.1`. All steps must say OK. Look at the PDF pictures in `tests/out/png/`.
2. **Phone check.** On one Android phone, one iPhone and the laptop, go through `Phone_check.md` of the release. Best done with the new version opened from the computer before upload, or straight after upload before announcing it.
3. **Upload.** On github.com → `cstwp12-admin/wp12-sdr` → **Add file → Upload files**. Drag in the *contents* of the upload folder (not the folder itself). Paste the commit message from `Commit_message.txt`. **Commit changes**.
4. **Wait for the green tick.** GitHub checks the published app after every upload (about 2 minutes): a green tick ✓ or a red cross ✗ appears beside the commit on the **Code** tab, with details under **Actions**. A red cross means something is missing or broken: do not announce the update; send the Actions page to Claude.
5. **Check the live app.** Open https://cstwp12-admin.github.io/wp12-sdr/ with signal; Setup shows the new version at the bottom (a phone that had the app open shows a *Reload* bar).
6. **Announce.** Post the WhatsApp message with the update card.

Folders whose names start with a dot (`.github`) are sometimes left out by drag and drop. If **Actions** shows no runs after an upload, open the `.github/workflows` folder on GitHub; if it is missing, use **Add file → Create new file**, type `.github/workflows/check.yml` as the name, paste the content of that file, and do the same for `.github/smoke.py`.

## Undoing a bad release

The previous version is always in `_releases\v1.x.x`. Upload the app files of that folder the same way (leave out the release texts and the update card: `Commit_message.txt`, `WhatsApp_*.txt`, `Phone_check.md`, `Release_notes.txt`, `V1.x.x_Update_Card.*`), with the commit message `v1.x.x – Back to the previous version`. Phones pick it up the next time the app opens with signal. Stored data is never changed by a version, so going back is safe. Then ask Claude to find and fix the problem, and release it as the next number (never reuse a number).

## When a user reports a problem

1. Ask for **Setup → Send feedback on WhatsApp** from that phone. From v1.3.2 the message carries the phone type, the app version and the latest errors on that phone (*Recent errors on this phone*, with the time and where in the app). Setup → *Copy error list* gives the whole list.
2. If GPS is involved: **GPS test → Copy details**.
3. A screenshot of the screen and the PDF or captioned photo, if the problem is in an output.
4. Give these to Claude with a description of what the user was doing.

How the CLAUDE.md priorities work: **must fix** (stops a report, loses data, prints wrong information) goes out within 1–2 days as the next 1.x.y; **should fix** goes in the next 1.x.y or the next planned release; **later** goes on the roadmap list.

## The checks

| Check | What it covers |
|---|---|
| `tests/test_app.py` | The whole app on a phone-sized screen: photos, tags, report details, PDF, captioned photos, WhatsApp text, ZIP, RFI record, Register, Quick post, RFI list, scanner, drawings (212 checks) |
| `tests/test_v131.py` | Report from selected photos, open again to correct (Rev. 2), back up and restore, rotate, GPS with a simulated position, date and GPS inside saved photos |
| `tests/test_v132.py` | Error log, missing photos, iPhone Home Screen notice, low-space notice, year-end reminder, removing kept reports |
| `tests/test_v128.py`, `tests/*.test.cjs` | Save & share: folders, file names, retry, offline PDF viewer |
| `tests/test_upgrade.py <old app>` | Makes data in the previous version, opens the new one at the same address, and checks that nothing was lost or changed |
| `.github/smoke.py` | The quick check GitHub runs on the published files after each upload |

`tools/check.py` runs them all. Setting up a computer to run them (once):

```
pip install Markdown playwright
python -m playwright install chromium
```

Node.js 20 or later is needed for the Node checks; `pdftoppm` (poppler) for the PDF pictures.

In some cloud test machines the browser closes when the Save & share check reads a stored test folder back after a reload; the check then reports *SKIP remembered folder after reload* and goes on. Check that one step by hand on a laptop (Save & share → pick a folder → reload → the folder is remembered).

## The libraries inside the app

The app uses open-source libraries, kept as files in `src/libs/` (no internet needed once the app is loaded). Reviewed for v1.3.2 (29 Nov 2026):

| Library | Version in the app | Used for | State | Decision |
|---|---|---|---|---|
| jsPDF | 2.5.1 | Making the PDFs | Newer versions (3.x, 4.x) fix three security issues: two need a crafted image passed to `addImage` (the app passes only the user's own photos, logos and drawings, re-encoded on the phone), one affects only the Node.js server build (not used) | Keep for 1.3.x and 1.4.x. Update to the current version in 1.5 (moved from 1.4), with every PDF layout drawn and compared before and after |
| pdf.js | 3.11.174 (legacy build) | Preview, drawings from PDF, Import PDF | The known issue in versions before 4.2.67 (code run from a crafted PDF font) is blocked by `isEvalSupported: false`, which every call in the app sets | Keep; a newer legacy build when 1.5 updates jsPDF. Any new `getDocument` call must also set `isEvalSupported: false` |
| JSZip | 3.10.1 | ZIP files, backups, Word files | Current release; no open issue known | Keep |
| qrcode-generator | 1.4.4 | QR codes | No open issue known | Keep |
| jsQR | 1.4.0 | Reading QR codes where the phone has no reader of its own | No longer updated by its author; works | Keep. If it ever breaks, phones with a built-in reader (most Android Chrome) still scan; others can paste the link |
| heic2any (with libheif, libde265) | 0.0.4 | Converting HEIC photos on Android and laptops | No longer updated by its author; it decodes only the user's own photos | Keep. Fallback if it fails on a new phone: set the camera to JPG (the user guide says how); a replacement would be a current libheif build |

Rule: a library is updated only for a security fix that affects how the app uses it, or when a phone or browser stops working with it, and always with the full checks and the PDF pictures. When a library is added or replaced, update `THIRD_PARTY_LICENSES.md` and Setup → About and licences.

## Project data

The activity list, structures and zones are in `src/config/activities_and_structures.py`. After changing them, raise its `"version"`, build, and run `python tools/make_setup.py` to refresh `setup.json` for every phone. Do not run `make_setup.py` otherwise: each run makes every phone reload the setup.
