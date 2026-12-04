# Store screenshot brief (2026-12-03)

Decision (owner, 2026-12-03): the new App Store and Play screenshots are made from a **new public demo gallery**, not from the Family folder
(the live Play shots came from a password-protected folder, which the emulator and the iOS CI cannot open without a password).
Plan and reasons: [ASO-PLAN.md](../ASO-PLAN.md) section 5. Nothing here is published by code.

## What to create on SmugMug (about 15 minutes)

A public **folder** named `SmugView Demo` that holds 4 to 6 public galleries, so a folder view fills the screen like a site's Home:

| Needed for | What the demo must contain |
|---|---|
| "Open any SmugMug site by name" (browse grid) | The folder with 4 to 6 galleries, each with a cover photo (animals, nature, food or objects, any colourful subject) |
| "Search every gallery at once" | Photo titles or captions that share a word across galleries (for example "alpaca", "heron"), so one search finds photos in several galleries |
| "Filter thousands of photos by tag" | The same keywords on many photos (for example `animals`, `farm`, `birds`), and a few photos that have none |
| "Camera details at a glance" | At least one gallery whose photos keep their camera data (camera, lens, aperture, shutter, ISO, date) |
| "Full-screen photos", "Keep galleries offline", "Share" | A gallery of 12 to 20 good landscape and portrait photos |

Rules (so the images can go in a public store listing):
- Photos you took yourself, with no identifiable people (no faces, no children) and no readable licence plates, street signs or house numbers.
- No password, no hidden gallery, no "unlisted". Check by opening the link in a private browser window.
- Do not remove camera data from the originals (the info screenshot needs it).
- Fixed names and photo titles you are happy to see in a store listing for years.

Then send me the folder link (or the nickname and folder name). I will check it with the read-only SmugMug API and a private-window style check before using it.

## Screenshots (same order on both stores)

| # | Headline | Sub-line | Scene |
|---|---|---|---|
| 1 | Open any SmugMug site by name | No account needed | Folder or site browse grid (the demo folder) |
| 2 | Search every gallery at once | Newest or oldest first | Search results for the shared word |
| 3 | Full-screen photos, pinch to zoom | Swipe to browse, any orientation | Viewer with a portrait or landscape photo filling the frame |
| 4 | Filter thousands of photos by tag | Include or leave out keywords | Tag filter with one tag chip and a full grid |
| 5 | Camera details at a glance | Camera, lens, exposure and date taken | Info sheet over a visible photo (not a cropped, dark one) |
| 6 | Keep galleries offline | View them without a connection | The offline or Collections screen with a kept gallery |
| 7 | Share at the size you choose | Link, QR code, Mobile or Original | The share sheet |
| 8 | Cast to your TV | Chromecast, AirPlay and more | Only after casting is confirmed on a real device |

Sizes: Play phone 1080x1920 canvas; iPhone 1206x2622; iPad 13-inch 2064x2752. Captioning: `scripts/caption-screenshots.py` (real screen under a caption, flat PNG, no alpha).
A variant with the phone frame tilted a few degrees (caption kept straight) is made as a test, not as the default.

## Result (2026-12-04): what was made and how to make it again

Demo content: public folder `Cuddly Animal Farm` (node `DJZTcN`) with Alpacas (album `BtQ4Bx`), Goats, Cows and Calves, Pigs and Sheep: 19 photos, titles, tags (`Animals`, `Farm`, `2026` plus the animal), camera data kept. The old `Demo Gallery` album was deleted.
Search runs scoped to that folder: "alpaca farm" finds the 4 alpacas and nothing from the owner's private galleries (an entire-site search for "alpaca" also returned photos from a private gallery, 2026-12-03).

| Set | Files (local only, `build/store-shots/`) | Shots |
|---|---|---|
| Play phone 1080x1920 | `play-v2/` | 1 folder, 2 search, 3 viewer, 4 tags, 5 info, 6 offline, 7 share |
| iPhone 1206x2622 | `ios-final/iphone/` | 1 folder, 2 search, 3 viewer, 4 tags, 5 info, 6 offline, 7 share size |
| iPad 2064x2752 | `ios-final/ipad/` | same seven |
| Tilted test | `play-tilt/`, `ios-tilt/{iphone,ipad}/` | 3 shots each, `TILT=6 python scripts/caption-screenshots.py ...` |

- Android: emulator SmugView34, local debug build, demo status bar (`sysui_demo_allowed`, clock 0941, battery 100); raw captures in `v2/`.
- iOS: `ios-store-screenshots.yml` on `spike/ios-stage3`, runs 47231755616 (album-grid photo info share size), 47238290289 (folder, search-folder) and 47421163036 (tags, offline), ~48 min each. Inputs: `site=idzifamily album_key=BtQ4Bx album_title=Alpacas image_key=xwNcb9L folder_node=DJZTcN search_query="alpaca farm"`. The default simulators were gone on the Xcode 27.1 runner: now `iPhone 18 Pro` and `iPad Pro 13-inch (M5)`. New scenes `folder`, `search-folder`, `tags` and `offline` use `SMUGVIEW_DEMO_FOLDER` / `_SEARCH` / `_TAGS` / `_OFFLINE` (iosMain `IosApp.kt`, `DemoHooks`, inert in a normal launch; the offline scene waits 50 s for the kept gallery to download).
- Not anywhere: cast (needs a real-device test). The iOS offline shot shows one kept gallery (Alpacas, 4 MB); the Android one shows two (Goats 3 MB, Alpacas 4 MB).
- Known weak spots: shot 1's header is the site's banner (a plush toy), not an animal; the iPad folder and search shots leave the lower half empty.
- Nothing here is uploaded. The store listing, ASO copy and uploads need the owner's yes.
