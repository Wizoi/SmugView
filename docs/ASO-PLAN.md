# Store listing optimisation plan (ASO) for SmugView

Prepared 2026-12-03 for the owner, who asked for research on getting more search visibility and installs on both stores.
**Nothing here has been applied.** The live listing files (`app/src/main/play/listings/`) and the App Store Connect text are unchanged;
every proposal below is copy-ready but needs your yes (Play changes go out with `publishListing`; App Store text is pasted by hand).
Where a claim could not be verified, it says so. Keyword search volumes are NOT available to me (no ASO tool access): the keyword
choices below are reasoned from how people look for this app, not measured. Measure first (section 6).

## 1. About the emails

"Your SEO is not efficient" emails are, in the sources found, the usual shape of cold sales outreach: a vague audit, alarming
screenshots, and a request to talk or give access. Unsolicited outreach is not automatically fraud, but do not share Play Console or
App Store Connect access, and do not pay anyone who guarantees rankings: no outside company controls either store's algorithm.
Your own consoles already show the real numbers (section 6), so any claim in an email can be checked against them.
Sources: [MobileAction on black-hat ASO](https://www.mobileaction.co/blog/black-hat-aso-app-store-optimization),
[red flags when hiring an ASO company](https://www.tekrevol.com/blogs/app-store-optimization-company-red-flag/).

**One of the pitch pages (owner's screenshot, 2026-12-03).** It shows a "Today" and a "Rebuilt" App Store card, a "page score" of 34 going to 81, and two prices: $19 a month ("we publish it", keyword ranks, weekly report, A/B tests, languages) or $29 once for the text and screenshots with the owner uploading them. The score is the vendor's own number, not an Apple or Google metric. Their "rebuilt" name, `SmugView: SmugMug Photo Viewer` (30 characters), puts the SmugMug trademark in the name, which is the Apple guideline 2.3.7 risk in section 4.1, so do not copy it. Their subtitle, `Browse galleries, save offline` (30), is acceptable and is close to the subtitle options below. Their mock's screenshots no longer load (images hotlinked from their server). Everything they offer is in this plan for free.

## 2. What the stores index (and the limits)

| Field | Apple App Store | Google Play |
|---|---|---|
| Name / title | 30 chars, strongest text field | 30 chars (was 50 until 2021), strongest text field |
| Subtitle / short description | Subtitle 30 chars, indexed | Short description 80 chars, indexed; mainly a conversion line |
| Keywords | 100-char hidden field, comma separated, no spaces; do not repeat words already in name or subtitle | No hidden field |
| Long description | 4000 chars, **not** used for ranking, only for conversion | 4000 chars, **indexed**; natural repetition of key phrases (vendors suggest about 2.5 to 3 percent) helps, stuffing is penalised |
| Screenshots | Up to 10 per size; vendors report Apple may read caption text for discoverability (unconfirmed, see below) | Up to 8 phone screenshots; feature graphic 1024x500 |
| Not text | Ratings and reviews, conversion, retention, in-app events | Ratings and reviews, installs, retention, technical quality |

Sources: [AppTweak, App Store ranking factors](https://www.apptweak.com/en/aso-blog/app-store-ranking-factors),
[AppTweak, Google Play ranking factors](https://www.apptweak.com/en/aso-blog/google-play-ranking-factors),
[AppRadar, ranking factors](https://appradar.com/academy/app-store-ranking-factors), [Moburst, Google Play ASO](https://www.moburst.com/blog/aso-for-google-play-the-complete-ranking-strategy-guide/).
**Caveat:** these are vendor blogs; neither store publishes its weights. A figure quoted by one of them (84.2 percent of ranking
gains tied to the short description) could not be traced to a source and is not used here.

**Screenshot text on Apple:** [Appfigures](https://appfigures.com/resources/guides/app-store-algorithm-update-2025) reported in 2025 that
Apple now reads some visible screenshot text for search; Apple reportedly said at WWDC25 the extraction uses AI. No Apple
document confirming it as a ranking factor was found, and AppTweak says there is no conclusive proof. Treat it as plausible: write captions
with real search words (photo gallery, search, tags, offline) because they also help people, at no cost.

## 3. Audit of the current listings

| Item | Now | Problem |
|---|---|---|
| Play title | `SmugView` (8 of 30) | Uses 27 percent of the strongest ranking field. The name is a made-up word, so it matches no search by itself |
| Play short description | 79 of 80, includes "SmugMug" and "no account needed" | Good. Keep as the control |
| Play full description | 2,061 chars, feature list | Indexed, but opens with generic wording and has no use-case section; "SmugMug" appears 6 times, fine for a nominative use |
| Play screenshots | 4 captioned (search, viewer, camera info, tags) | Only 4 of 8 slots; none shows browsing a site (the core job), offline, sharing, casting or new-gallery alerts; the search shot is half empty; the camera-info shot hides the photo |
| Play feature graphic | Tagline "Your SmugMug galleries, beautifully browsable." | "Your" implies the user's own galleries; the app is for anyone's public site. The phone shows the National Corvette Museum site, including its logo and name: third-party content, confirm you may use it |
| Icon | Neon aperture with a small "SmugView" wordmark | The wordmark is unreadable at launcher and search-result sizes, and store guidance generally says to avoid text in icons. Test an aperture-only icon |
| iOS name | `SmugView` (8 of 30) | Same wasted field |
| iOS subtitle | `Photo gallery browser` (21 of 30) | Fine words, but "photo" and "gallery" are repeated in the keyword field, which wastes 14 of its 100 characters |
| iOS live page (vendor's "Today" card, to verify in App Store Connect) | Subtitle shown as "No subtitle"; three screenshots without captions: a gallery grid, a viewer shot that is mostly black bars, a dark info sheet cut off at the edge | If the subtitle really is missing on the live page, the subtitle in `docs/store/ios-listing-text.md` may be saved only on the version in review (1.0.1) and not live yet: check which version holds it. The first three screenshots are what search results show, and no caption says what the app does |
| iOS keywords | 92 of 100 | Repeats `photo` and `gallery` from the subtitle; 8 characters unused |
| iOS promo text | 153 of 170 | Fine, but it lists features; the first words should be the job and "no account" |
| iOS description | Same as Play, with Keychain, AirDrop and Google Cast / AirPlay lines | Not indexed, so only conversion matters. `docs/store/ios-listing-text.md` itself warns that the AirDrop and cast lines were not confirmed on a real device: verify or remove them, because inaccurate metadata risks a rejection |
| Ratings prompt | None in the code (no Play In-App Review or `SKStoreReviewController` call found) | Ratings count and average are a ranking and a conversion signal on both stores. See section 5 |

## 4. Proposed copy

### 4.1 The trademark question (your decision)

"SmugMug" is the strongest search term for this app and also another company's trademark. Apple's guideline 2.3.7 says not to put
trademarked terms or popular app names in metadata, and developers have reported rejections even for a subtitle
([guidelines](https://developer.apple.com/app-store/review/guidelines/), [forum thread](https://developer.apple.com/forums/thread/791158)).
Google's policy bans spammy or repetitive keywords and performance claims such as "best" or "#1" in the title
([policy](https://support.google.com/googleplay/android-developer/answer/9898842)). `docs/PUBLISH.md` (2026-08-01) records that you confirmed the name
with SmugMug directly. So:
- **Do not put "SmugMug" in either store's name, title, subtitle or iOS keyword field.** It stays in the descriptions (nominative use, with the existing non-affiliation line) and in the Play short description, where it is already live.
- If SmugMug's confirmation is in writing, keep it ready for App Review. It does not make the keyword field safe, but it is the first thing a reviewer asks for.

**Decision (owner, 2026-12-04):** "SmugMug" goes back in. Play title is now `SmugView: Viewer for SmugMug` (28/30); the iOS keyword field has `smugmug` again (98/100; it was in 1.0 to 1.0.2 and passed review); the iOS name stays brand-free. Both descriptions name SmugMug and carry the non-affiliation line. One precedent found: "Sync Photo - SmugMug" by River Rock Logic (third party, App Store id340225110, updated 2025-04-18, same disclaimer). Smugly (a Mac app) was reportedly taken down in 2023; the reason could not be confirmed. Watch for any trademark complaint from SmugMug and keep the 2026-08-01 confirmation (docs/PUBLISH.md) ready.

### 4.2 Google Play

| Field | Proposed | Count |
|---|---|---|
| Title | `SmugView: Photo Gallery Viewer` | 30/30 |
| Short description (control, unchanged) | `Browse, search and save photos from any public SmugMug site, no account needed.` | 79/80 |
| Short description (test B) | `Open any public SmugMug site by name. Search, filter by tag, save, go offline.` | 78/80 |

Why the title: it adds the words people type (photo, gallery, viewer) to the most heavily weighted field without a claim or a trademark.
Fallback if you want it shorter: `SmugView - Gallery Browser` (26).

Full description (indexed, 1862/4000): a use-case lead, then the same feature list, so key phrases appear naturally.

```
SmugView is a fast, beautifully designed photo gallery viewer for public SmugMug sites. Type a SmugMug nickname or custom domain and browse a photographer's folders, galleries and photos in a smooth, gesture-driven app. No account needed.

FOLLOWING A PHOTOGRAPHER, TEAM OR EVENT?
Open their SmugMug site in one tap, see every gallery in one place, and sort from the first shot to the latest (or the other way round). Search a whole site at once, or narrow thousands of photos with tag filters.

WHAT YOU CAN DO
• Browse any public site: enter a SmugMug nickname to explore the full folder and gallery structure, covers and all.
• Search a whole site: find folders, galleries and photos in one search.
• Filter by tag: include or leave out keywords to get exactly the photos you want.
• Full-screen photo viewer: swipe between photos, pinch to zoom, and turn your phone sideways.
• See the details: camera, lens, exposure settings, capture date and keywords for any photo.
• Save and share: download full-resolution originals, or share a photo's link, a QR code or the picture itself at Mobile or Original size. Camera details and location are removed from shared pictures.
• Password-protected galleries: enter a gallery password once and SmugView remembers it securely on your device.
• Collections and offline: build your own collections and keep whole galleries on your phone to view without a connection.
• New-gallery alerts: follow a site and get a notification when it publishes a new gallery. Blue dots show what changed since you last looked.
• Cast to the big screen: send galleries to Chromecast, Roku and Fire TV devices right from your phone.

A short "How to use SmugView" guide is one tap away inside the app.

SmugView is an independent app built with the public SmugMug API. It is not affiliated with, endorsed by, or sponsored by SmugMug, Inc.
```

### 4.3 Apple App Store

| Field | Proposed | Count |
|---|---|---|
| Name | `SmugView: Photo Gallery Viewer` | 30/30 |
| Subtitle (A) | `Browse any public site by name` | 30/30 |
| Subtitle (B, test) | `Search, tag filter, go offline` | 30/30 |
| Keywords | `photographer,portfolio,album,slideshow,tags,search,offline,cast,airplay,zoom,exif,download` | 90/100 |
| Promotional text (changeable without review) | `Open any public photo site by name. Search all galleries, filter by tag, save full-size photos and keep galleries offline. No account needed.` | 141/170 |

Keyword logic: the name already indexes `photo`, `gallery`, `viewer`; subtitle A adds `browse`, `public`, `site`, `name`; the keyword field now carries only
new words (photographer, portfolio, album, slideshow, tags, search, offline, cast, airplay, zoom, exif, download). No overlap, no trademark, no spaces.
Apple combines words across name, subtitle and keywords, so singular forms are enough.

Description (not indexed, 1628/4000). **Before pasting, verify the Keychain, AirDrop-style sharing and Google Cast / AirPlay claims on a real device, or delete those lines.**

```
Open any public SmugMug photo site by name and browse it the way it deserves: fast, full screen and free of clutter. No account needed.

Following a photographer, team or event? See every gallery in one place, search the whole site at once, and narrow thousands of photos with tag filters.

WHAT YOU CAN DO
• Browse any public site: enter a SmugMug nickname or custom domain to explore its folders and galleries.
• Search and filter: find folders, galleries and photos in one search, or include and leave out tags.
• Sort by when the photo was taken: first shot to latest, or the other way round.
• Full-screen viewer: swipe between photos, pinch to zoom, use your iPhone or iPad in either orientation.
• Photo details: camera, lens, exposure settings, capture date and keywords.
• Save and share: save full-resolution originals to your Photos library, or share a link, a QR code or the picture at Mobile or Original size. Camera details and location are removed from shared JPEGs.
• Password-protected galleries: enter a password once and SmugView keeps it in your device's Keychain.
• Collections and offline: build your own collections and keep whole galleries on your device.
• New-gallery alerts: follow a site and get a notification when it publishes a new gallery. Blue dots show what changed since you last looked.
• Big screen: send galleries to a Chromecast or other Google Cast device, or to an AirPlay display.

A short "How to use SmugView" guide is one tap away inside the app.

SmugView is an independent app built with the public SmugMug API. It is not affiliated with, endorsed by, or sponsored by SmugMug, Inc.
```

## 5. Images and engagement

1. **Screenshot order (both stores).** Only the first three show without scrolling in App Store search results, and vendors say most visitors never scroll
   ([AppTweak guide](https://www.apptweak.com/en/aso-blog/how-to-optimize-your-app-screenshots); the percentage figures there are unattributed). The first three must tell the whole story on their own:
   1. **"Open any SmugMug site by name"**: the site Home grid, your strongest picture (today it exists only inside the feature graphic). Sub-line: "No account needed".
   2. **"Search every gallery at once"**: the existing search shot, filled to the bottom of the frame.
   3. **"Full-screen photos, pinch to zoom"**: the existing viewer shot.
   4. "Filter thousands of photos by tag": the existing tags shot.
   5. "Camera details at a glance": re-shoot with the photo visible above the sheet.
   6. **"Keep galleries offline"**: new.
   7. "Share at the size you choose": new (link, QR code, Mobile or Original).
   8. "Cast to your TV": new, only after casting is confirmed on a real device.

   Captions lead with a benefit, not a feature name, and use the search words naturally. Keep one visual style across the set.
2. **Use your own photos in every screenshot and in the feature graphic.** The iOS screenshot workflow (`ios-store-screenshots.yml`) defaults to SmugMug Films content and is marked
   "NOT FOR THE STORE". The Play set shows alpacas (it looks like a gallery you control), which is right; the feature graphic does not.
3. **Feature graphic:** change the tagline to something true for any site, for example "Any SmugMug gallery, beautifully browsable.", and show your own site in the phone.
4. **Icon test:** the aperture without the wordmark. The wordmark is below legibility at icon sizes.
5. **Ratings and reviews:** add an in-app rating request at a success moment (after saving a photo, or the third gallery opened) through Google's In-App Review API and Apple's
   `SKStoreReviewController`; never ask on launch and never offer anything in return. This is a feature change in the app, not a listing change; say if you want it built.
6. **What's New and release notes:** one plain line about the user benefit; the current notes are fine.
7. **Localisation (lower priority):** Google Play can show a translated listing per language; your console's country report says which languages matter. No verified evidence was
   found on whether Apple indexes secondary-locale keywords in the US storefront, so do not rely on that trick.

## 6. Measure before and after

I cannot see your consoles. Export 28 days of the following first; your own baseline is the benchmark, not the figures below.

| Metric | Apple (App Store Connect, App Analytics) | Google Play (Play Console, store listing acquisition) |
|---|---|---|
| Visibility | Impressions; share from Search vs Browse vs Web referrer | Store listing visitors; Search vs Explore; search terms report (which words lead to installs) |
| Tap-through | Product page views / impressions | Listing visitors / impressions |
| Conversion | App units / product page views | Installers / listing visitors |
| Quality | Rating average and count | Rating average and count; Android vitals (crash and ANR rates) |

For Apple search popularity per keyword, a free Apple Search Ads Advanced account is the usual source (I could not verify the current screens; check Apple's docs).

**Benchmarks disagree widely.** Conversion (views to installs) quoted for photo apps ranges from roughly 20 to 35 percent across several 2026 aggregates, and one set of pages cites
60.8 percent on the App Store, an outlier of unclear origin ([Adapty](https://adapty.io/blog/app-store-conversion-rate/),
[Appalize](https://www.appalize.com/blog/case-studies/app-store-conversion-rate-benchmarks-by-category-2026)). Use them only as a sanity range.

**Testing with little traffic.** Google Play listing experiments (one graphics experiment or up to five localised experiments at a time, a week or more) and Apple's product
page optimisation (up to three treatments of icon, screenshots and preview) both need enough visitors to reach significance. Vendor case studies of big lifts are selected successes, and
no independent typical lift was found ([Google](https://developer.android.com/distribute/best-practices/grow/store-listing-experiments),
[Apple](https://developer.apple.com/app-store/product-page-optimization)). With "barely any users" a test may never conclude. So: change one thing at a time, note the date,
compare the four weeks before and after, and use the experiments only if your visitor count allows it.

## 7. Suggested order

1. **First, no app change:** Play title and Apple name; Apple subtitle and keywords; Apple promo text; export the 28-day baselines. (Apple name, subtitle and keywords apply with the next version submission; promo text changes any time.)
2. **Next:** new screenshots (own photos, order above), the feature graphic tagline, the icon test.
3. **After verification on a device:** the casting and sharing lines on iOS, and the cast screenshot.
4. **When you ask:** the in-app rating request, localisation, listing experiments.

## 8. Not verified

- No keyword volumes or competitor rankings (no ASO tool access).
- The conversion benchmarks above; vendor numbers disagree.
- Whether Apple ranks on screenshot text; whether Android vitals thresholds change Play ranking (searched, nothing found).
- SmugMug's own listing, for reference: iOS "SmugMug - Store & Share Photos", subtitle "Unlimited, full-res, secure" ([App Store](https://apps.apple.com/us/app/-/id364894061)); its Play title could not be confirmed.
