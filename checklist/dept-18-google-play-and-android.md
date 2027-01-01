---
dept: 18
name: Google Play and Android
applies_when: [android]
checks: 18
---

# Dept 18 — Google Play and Android

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

Department 14 is Apple's machine; this one is Google's. Play runs its own rejection and suppression system, with its own deadlines, and none of it is covered by the iOS checks.

- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: The build targets the API level Play currently requires: since 31 Aug 26, new apps and updates must target Android 16 (API 36), and an app that has not updated must target at least API 35 to stay visible to new users. Test it: the release build's targetSdk meets the current requirement, checked against Play's published table on the day of the release, not from memory; the target-36 build is exercised on a real Android 16 phone and a ≥600dp tablet/foldable for forced edge-to-edge insets (3-button and gesture nav), predictive-back handling, and ignored orientation/resizability locks [Part 715]
- Check: The Google Play Billing Library is on the version Play requires (version 8 for new apps and updates from Nov 26). Test it: the billing dependency version in the release build matches Play's current requirement; every Play purchase or subscription is acknowledged server-side, after verification, well inside Play's 3-day auto-refund window [Part 715]
- Check: The app supports 16 KB memory page sizes — from 1 Feb 27 Play will not release updates that do not. Test it: every native library in the bundle is 16 KB aligned, verified with the alignment check on the release build [Part 715]
- Check: Android vitals are watched against Play's bad-behavior lines (about 1.09% daily crash rate, 0.47% ANR rate) and crossing one is treated as a launch-blocking incident, because Play suppresses apps that cross: they stop being recommended and found, with no dialog ever announcing it [Part 715]
- Check: A Play pre-launch report on a closed track is run and read before every production release — Play hands every developer a free device-farm report, and skipping it ships device-specific crashes blind [Part 715]
- Check: Media access follows Play's photo and video permissions policy: the system photo picker is used instead of full-library access, or the declaration for broad access is filed and true; the same system-picker rule applies on iOS (PHPicker), so neither platform ever prompts for full photo-library access to pick one image [Part 715]
- Check: Every special permission is justified or gone: foreground service types declared per service, exact alarms and all-files access removed unless the core feature needs them, each with its Play declaration filed; target-36 builds migrate legacy BODY_SENSORS to the granular android.permission.health.* set, use the system Contact Picker instead of broad READ_CONTACTS, and never run a foreground service for geofencing [Part 715]
- Check: Account deletion exists in both places Play demands: inside the app AND at a public web link carried on the Data Safety section — the web-link half is the one that gets Android apps removed, and the iOS checks do not cover it [Part 715]
- Check: Play App Signing is on and the upload key is backed up in two places, with the loss procedure written down — a lost upload key is recovered only through a support process measured in days, mid-launch [Part 715]
- Check: Health data use is declared: the Play health apps declaration and the Health Connect permission rationales match what the app actually reads — a fitness app's health permissions are a declaration category of their own, and a mismatch is a policy strike [Part 715]
- Check: A new personal Play developer account has completed Play's 12-tester / 14-day continuous closed-testing requirement (or the account is a D-U-N-S verified Organization) well ahead of launch, with “Production access granted” confirmed in Console [Part 721]
- Check: Play Console's IARC content-rating questionnaire, Target Audience & Content declaration, and Ads declaration are completed and refreshed whenever features change [Part 721]
- Check: On Android 13+, the notification runtime permission is requested at the moment notifications are first needed, and the app works fully (with an in-app explanation) when the user denies it [Part 722]
- Note: Links into the app land in the app, not the store — verified Android App Links open the installed app directly, and where the app is not installed the link defers through the store listing to the same destination after install; this is the Android half of the deep-link rule settled in Part 340 (Google Play Instant was discontinued in Dec 2025, so there is no instant-app path) [Part 340]
- Check: The release build ships with `android:debuggable` off. Test it: read the merged manifest of the shipped release APK/AAB; `debuggable` true is a finding [Part 764]
- Check: App-data backup is off or scoped (`allowBackup=false`, or backup/data-extraction rules that exclude tokens and user data), so app data cannot be copied off the device with `adb backup` [Part 764]
- Check: No content provider is exported without a permission, and exported components are the minimum the app needs. Test it: read the merged manifest; an exported provider with no `android:permission` is a finding [Part 764]
- Check: No app file or preferences store is created world-readable or world-writable — `MODE_WORLD_READABLE` and `MODE_WORLD_WRITEABLE` never appear in the shipped code [Part 764]
- Check: WebViews never grant file access from file URLs — `allowFileAccessFromFileURLs` and universal access from file URLs stay off, so a loaded page cannot read other files or origins [Part 764]
