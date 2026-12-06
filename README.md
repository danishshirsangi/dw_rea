# Diskwala Android APK — Static Research Notes

This repository contains independent analysis utilities and observations about the supplied Diskwala Android package. It is intended for interoperability/security learning and code inspection.

> **Scope:** static inspection only. This repository does not contain the APK, decompiled application source, credentials, access tokens, signed playback URLs, stream extraction, or mechanisms to bypass advertising, subscriptions, authentication, or other access controls.

## Current findings

- Android package observed: `com.diskwalaapp`.
- The supplied XAPK contains the base APK plus ABI/language/density split packages.
- The base APK contains eight DEX files (`classes.dex` through `classes8.dex`).
- Static strings expose API base URLs `https://api.diskwala.com/api/v1/` and `https://api.diskwala.com/api/v2/android/`.
- A share-link pattern was found in DEX strings:

  ```regex
  (?i:https?://(?:www\.)?diskwala\.com/|diskwala://)(app|creator|playlist)/([a-fA-F0-9]{24})/?(?:\?[^#]*)?(?:#.*)?
  ```

  It indicates URL shapes for `app`, `creator`, and `playlist`, each with a 24-hex-character identifier. This is a static string observation, not confirmation of server-side resolution behavior.
- Ad-related route strings observed: `/webview/v2/interstitial/get`, `/webview/v2/prefetch`, `/webview/v2/reward/get`, and `/v3/get_vast/`.
- Class/package name strings include `com.diskwalaapp.ads`, `com.diskwalaapp.auth`, `com.diskwalaapp.player`, and `com.diskwalaapp.download`.

## What is not established yet

The static string scan does **not** reveal enough to assert the exact share-link resolution endpoint, HTTP method, request body, required headers, auth/session behavior, response schema, or playback URL construction. The ad route strings also do not establish the full ad decision flow. These require deeper code-level analysis and, where authorized, observation of normal app behavior. Do not treat guesses or example API calls as confirmed implementation details.

## Tools

- `scripts/apk_inventory.py` — summarize an APK/XAPK container and DEX metadata; extract safe string indicators without printing likely secrets.
- `scripts/parse_share_link.py` — validate and parse the public share-link shapes found in the static scan. It does not contact Diskwala servers.

## Usage

```bash
python3 scripts/apk_inventory.py /path/to/package.xapk
python3 scripts/parse_share_link.py 'https://www.diskwala.com/app/0123456789abcdef01234567'
```

No third-party Python dependencies are required.

## Reproducibility / provenance

Findings were recorded from the user-provided package `com.diskwalaapp_27.8.xapk` and its extracted base APK. The local analysis environment had no JADX/apktool/Androguard available during this pass, so this is not a complete decompilation. Hashes of the eight DEX files are in `reports/dex_sha256.txt`.

## Legal and ethical note

Only analyze software and traffic you are authorized to inspect. Respect the service's terms, copyright, privacy, and access controls. This project intentionally avoids automating ad skipping, protected-media retrieval, or replaying private session credentials.
