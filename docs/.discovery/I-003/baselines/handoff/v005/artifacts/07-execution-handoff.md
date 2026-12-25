# 07-execution-handoff

## From T-024 — 2026-12-25

- An Android trial app must exclude its own data from Android cloud backup and device-to-device transfer (`android:allowBackup="false"`, `android:fullBackupContent="false"` and a `dataExtractionRules` XML excluding the database from `<cloud-backup>` and `<device-transfer>`; `allowBackup="false"` alone does not stop device transfer on Android 12+), otherwise the records leave the phone through the Google account that Q-130 says must hold no project data.

## From T-024 — 2026-12-25

- Facts to carry into the packet's Android notes: the ARCore 1.58.0 AAR manifest declares `minSdkVersion 24`, `targetSdkVersion 37`, no `uses-permission` and no `uses-feature` (so `com.google.ar.core=optional` alone is enough for a non-AR phone to install the app), and the ARCore terms require the app to disclose its use of Google Play Services for AR.
