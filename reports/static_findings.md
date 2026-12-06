# Static findings (current pass)

## Package layout

- XAPK observed: `com.diskwalaapp_27.8.xapk` (137 MiB in the analysis environment).
- Base APK observed: `com.diskwalaapp.apk` (66 MiB in the analysis environment).
- Split packages listed in the XAPK: `config.arm64_v8a.apk`, `config.en.apk`, and `config.hdpi.apk`.
- Base APK contains eight DEX files.

## DEX SHA-256

See [`dex_sha256.txt`](dex_sha256.txt).

## Network-related strings

| Type | Observed string | Confidence |
|---|---|---|
| API base | `https://api.diskwala.com/api/v1/` | Confirmed literal in DEX strings |
| API base | `https://api.diskwala.com/api/v2/android/` | Confirmed literal in DEX strings |
| Ad-related route | `/webview/v2/interstitial/get` | Confirmed literal in DEX strings |
| Ad-related route | `/webview/v2/prefetch` | Confirmed literal in DEX strings |
| Ad-related route | `/webview/v2/reward/get` | Confirmed literal in DEX strings |
| VAST-related route | `/v3/get_vast/` | Confirmed literal in DEX strings; exact role inferred from name only |

## Share links

A regex literal was found that recognizes `app`, `creator`, and `playlist` paths with a 24-character hexadecimal ID. The local parser in `scripts/parse_share_link.py` implements only that syntax. It does not resolve IDs or call APIs.

## Unanswered questions

- Which request resolves a share link into content metadata?
- Are `app`, `creator`, and `playlist` resolved by one route or separate routes?
- What method, payload, headers, and session state are required?
- What response model is used to represent playback sources?
- How is the player configured after content metadata is received?

No answers to these questions are asserted by this report. No server calls were made as part of this static pass.
