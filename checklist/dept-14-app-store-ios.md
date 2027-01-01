---
dept: 14
name: App Store, iOS
applies_when: [ios]
checks: 42
---

# Dept 14 — App Store, iOS

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

## Style exemplar — Part 493 (the "Allow" reel)

This is the shape every check in this file follows: a verifiable action, the exact rule, the source. From the reel on Apple permission screens — 3 new checks + 1 merge for this file's App Store / iOS section:

- Check: the purpose string says what the app will actually do with the permission — "Microphone access is needed for a better experience" is Apple's example of what NOT to write (a vague benefit, no actual use) [Part 493] 
- Check: the pre-permission (pre-alert) screen's button never says "Allow" — or "Allow access", "Configure Location Access", or any similar term; Apple calls it manipulation (two "Allow" buttons in a row and people tap the second without reading); use "Continue" or "Next" instead [Part 493] 
- Check: the pre-permission screen has exactly one button and nothing else — a "Not now" button got an app rejected (March 2026, Guideline 5.1.1(iv)); Apple HIG: "Include only one button" [Part 493] 
- Check: if the user taps "Don't Allow" on any permission, the app still works — every feature degrades gracefully, no endless spinner, no dead screen; one app's spinner never stopped after a denial and it was rejected (Guideline 2.1) [Part 493] 

---

The four checks above are the shape every check in this checklist follows; they also appear as checks in this department below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Verify Sign in with Apple is offered alongside Google and email so nobody is locked out by losing one account — and Apple goes on top: email-only sign-up costs sign-ups, about 4 in 5 new sign-ups pick Apple or Google over email once offered, about half pick Apple (one Face ID tap, nothing to type). Rule 4.8: if the app offers Google sign-in, App Store rules require a private option (Sign in with Apple) next to it [Parts 134, 538] 
- Check: The app offers a home-screen widget for its glanceable core (today's state, the next action) in the sizes iOS offers, and the widget deep-links to the screen it shows. Test it: add the widget — its content matches the app's current data, and tapping it lands on that screen [Part 712] 
- Check: Long-pressing the app icon offers shortcuts to the top actions (the two to four things users open the app for), and each shortcut lands on that action's screen, signed-in state permitting. Test it: long-press and run each shortcut; each lands where its label says [Part 712] 
- Check: The app's searchable content is indexed for iPhone search (Spotlight) — a user can find their own content from the phone's search and land on it inside the app; indexing is on-device only, and content leaves the index when it is deleted or the user logs out. Test it: create content, search its name in iPhone search; it appears and opens at the right place [Part 712] 
- Check: Verify the app is Capacitor-wrapped, since a pure web app cannot read the on-device health hub [Part 101]
- Check: Verify Capacitor works-like-native is the approved wrapper approach [Part 156]
- Check: One Custom Product Page exists per audience (serious lifters, data people, new lifters), each with matching screenshots and keywords, and downloads and conversions are compared per version [Part 318]
- Check: Product Page Optimization runs from launch day — up to three alternate screenshot/icon/preview versions tested on real organic traffic, a winner only counts at 90% confidence [Part 369]
- Check: The app is nominated for featuring in App Store Connect at launch (App Launch type), and again at every major update and content drop [Part 356]
- Check: Instant entry points are per-platform, and both paths are written down — on iOS, a shared item can open as an App Clip (a light slice of the app, no install). On Android there is no instant counterpart: Google Play Instant was discontinued (Dec 2025), so the Android path is verified Android App Links into the installed app, a store link with a deferred deep link for users without the app, or a web flow for the task. A platform path that is only assumed is a finding [Part 340] [DECISION — yours: instant entry points in scope for your app, or not; undecided = LATENT]
- Check: Localization is stress-tested, not assumed — every screen's layout is tested with German, the maximal-length stress case, to prove strings still fit and read; roughly 30% text expansion breaks nothing, and no user-facing string is hard-coded where a translation belongs [Part 356]
- Check: Use the real tab bar (Expo NativeTabs, SwiftUI TabView), never a hand-made one [Part 430]
- Check: Use SF Symbols, not thin web icons — they match the text [Parts 430, 452]
- Check: Use the system nav bar (headerLargeTitle, .navigationTitle) — the back button must not scroll away [Part 430]
- Check: Use a real sheet (Expo presentation: 'formSheet', SwiftUI .presentationDetents), never a web modal only an X closes [Part 430]
- Check: Ask for a review only after the aha moment (the first completed core action, or the first time the app's payoff screen renders), with the prompt on its own page carrying a small-team message, and A/B test how it appears (auto after 2 seconds vs a continue button that triggers it) [Part 375]
- Check: The rating ask uses the platform's own review prompt (StoreReview on iOS, Play In-App Review on Android), never a home-grown popup with its own stars; a custom “Enjoying the app?” dialog that renders stars itself is a finding. Test it: trigger the rating ask and confirm the system prompt appears; search the codebase for a custom star-rating dialog wired to the store [Part 1032]
- Check: Claim and spend the $100 Apple Search Ads credit per app account on a few keywords relevant to the app, once the listing is live [Part 376]
- Check: EULA link in the app and listing where required [Live doc — mirror gap found by Part 577; live in the doc, was missing from this checklist]
- Check: Nominate the app to get featured (Today's Tab, Editor's Choice, App of the Day) — any app can submit [Part 376]
- Check: The purpose string says what the app will actually do with the permission — "Microphone access is needed for a better experience" is Apple's example of what NOT to write (a vague benefit, no actual use) [Part 493] 
- Check: The pre-permission (pre-alert) screen's button never says "Allow" — or "Allow access", "Configure Location Access", or any similar term; Apple calls it manipulation (two "Allow" buttons in a row and people tap the second without reading); use "Continue" or "Next" instead [Part 493] 
- Check: The pre-permission screen has exactly one button and nothing else — a "Not now" button got an app rejected (March 2026, Guideline 5.1.1(iv)); Apple HIG: "Include only one button" [Part 493] 
- Check: If the user taps "Don't Allow" on any permission, the app still works — every feature degrades gracefully, no endless spinner, no dead screen; one app's spinner never stopped after a denial and it was rejected (Guideline 2.1) [Part 493] 
- Check: Verify a privacy manifest (PrivacyInfo.xcprivacy) ships in the build and declares every required-reason API the app and its third-party SDKs use — for React Native/Expo, check every native module and plugin, not just the app target; a missing manifest is a top upload-time rejection; and the manifest inside the actual archived build is parsed and validated as well-formed in every target — presence is not enough, a malformed manifest blocks the upload (Corey Daley's Purrchiver) [Part 653] 
- Check: Verify the App Store privacy nutrition labels and the Google Play Data Safety form declare every data type the app and every SDK in it actually collect at runtime — the single biggest rejection cause on both stores [Part 653] 
- Check: Verify the review notes hand the reviewer a working demo account, and the submitted build points at the production backend, live for the whole review window — never staging, never localhost; the demo account signs in cleanly from a review centre — no email-OTP/MFA wall it cannot pass and no IP/geography lockout tripped by overseas reviewer IPs [Part 653] 
- Check: Verify the current age-rating questionnaire is answered in App Store Connect before submitting — the 2026 questionnaire replaced the old one [Part 653] 
- Check: Verify the encryption declaration is set (ITSAppUsesNonExemptEncryption in the build, or the export-compliance answer in App Store Connect) so the build never sits in Missing Compliance [Part 653] 
- Check: Verify a Restore Purchases control exists and works for subscriptions and non-consumable purchases — and restore is tested from an already-entitled account state (signed in, subscription already active), not only from a fresh account, because the reviewer whose demo account is already subscribed may never be able to reach the Restore control (Pragathi Jayaram's Anovi review) [Part 653] 
- Check: Verify any personal data sent to a third-party AI is preceded by a consent modal that names the provider — Apple rejects without it [Part 653] 
- Check: Verify the store listing promises only features that ship in the submitted build, names no other platform or marketplace, and every support, privacy and marketing URL in the listing loads [Part 653] 
- Check: The app binary contains no links, pricing, or calls to action steering users to a web checkout for digital features, unless the build holds the platform entitlement that permits it in that storefront; digital goods inside the native binaries are bought through StoreKit / Play Billing or a region-specific external-purchase entitlement with its disclosure sheet [Part 721]
- Check: The actual store-signed binary (TestFlight / Play Internal) is tested end to end for production push delivery (production APNs/FCM credentials, not sandbox) and for the universal-link files: /.well-known/apple-app-site-association and assetlinks.json return 200 with the right content type, unobstructed by CDN/WAF bot rules; the purchase, restore, cancel, and grace-period flows are run end to end in Apple/Google sandbox on real devices before release [Part 721]
- Check: iOS builds are compiled with Apple's current minimum required Xcode and iOS SDK (per Apple's Upcoming Requirements table) and meet the minimum deployment target — verified from the built .ipa in CI [Part 721]
- Check: The compiled bundle's Info.plist App Transport Security carries no blanket NSAllowsArbitraryLoads = true exemption; any domain exception is narrow and documented [Part 721]
- Check: Every remotely gated or feature-flagged capability shipped in the binary is disclosed and testable in Notes for Review, and product-page creative assets carry no prices, discounts, or unverifiable claims [Part 721]
- Check: Every new In-App Purchase and subscription is attached to the App Store version submission with review screenshots and localised metadata, and the Sign in with Apple button matches official HIG styling and prominence against the other sign-in buttons [Part 721]
- Check: Every paid entitlement sold on the web is also purchasable inside the app via IAP; there is no web-only unlock a store reviewer can find [Part 722]
- Check: Before upload, the release build's build number is verified unused in the store's existing build inventory (App Store Connect / Play Console), not only incremented in CI — an auto-increment that desynced from the store's uploads produces a duplicate build number and a rejected upload (Mohit Kumar's Maffs: EAS auto-increment fell out of sync with App Store Connect) [Part 724]
- Note: context, not a check — Privacy sits under Legal: 495,673 Legal-section rejections (Privacy · 5.1) in the App Store Transparency Report 2025, filed with the correct label (Legal-section rejections, not total rejections) [Part 493]
- Note: WillAppleRejectMyApp is a free-summary tool: its free first summary is the only tier this checklist uses [Part 493]
- Note: the ASO title/subtitle/keyword-field checks live in dept 16 (Launch checklist) — the title carries the words people search, not the brand name alone; the subtitle leads with the best keywords and repeats nothing from the title; the keyword field uses its 100 characters; the change is measured against today's baseline [Part 500]
- Note: the launch-week tools shelf (Kickstart, Astro, RocketSim, AppScreens, Superwall, AppLaunchpad, ASO.dev) and the screenshots-first rule live in dept 16 (Launch checklist) [Part 503]

- Verify: Any rating, award, or review count shown inside a screenshot matches the live store listing exactly at ship time — a screenshot that overstates the rating is a misleading-metadata risk [Part 695] 

- Check: The app never downloads, interprets or executes code that changes its behaviour after review (App Store Guideline 2.5.2) — no remotely pushed JS or native code paths outside the store update channel and the guideline's narrow interpreted-code exceptions; an AI feature that generates code and runs it inside the app is the same violation. Test it: inventory every remote-code and hot-update mechanism in the build and name the exception each one claims (Apple pulled the AI coding app Anything under 2.5.2 and restricted Replit and Vibecode updates on the same ground) [Part 725]
- Check: App Transport Security stays on — any exception is a named per-domain entry with a reason, never `NSAllowsArbitraryLoads` for the whole app. Test it: read the shipped Info.plist [Part 764]
