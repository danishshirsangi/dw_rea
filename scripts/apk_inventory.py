#!/usr/bin/env python3
"""Create a minimal, secret-conscious inventory of an APK or XAPK."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

DEX_RE = re.compile(r"^classes(?:[2-9][0-9]*)?\.dex$")
INDICATORS = {
    "api_base_urls": re.compile(rb"https://api\.diskwala\.com/api/v[0-9]+(?:/android)?/", re.I),
    "ad_routes": re.compile(rb"/(?:webview/v[0-9]+/(?:interstitial/get|prefetch|reward/get)|v[0-9]+/get_vast/)"),
    "share_link_regex_fragments": re.compile(rb"diskwala\\?\.com|diskwala://|playlist|creator", re.I),
}

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def inspect(path: Path) -> dict:
    report = {"file": path.name, "size_bytes": path.stat().st_size, "sha256": sha256(path.read_bytes()), "entries": [], "dex": [], "indicators": {k: [] for k in INDICATORS}}
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        report["entries"] = names[:100]
        report["entry_count"] = len(names)
        for name in names:
            if name.lower().endswith(".apk") and name != path.name:
                info = archive.getinfo(name)
                report.setdefault("nested_apks", []).append({"name": name, "size_bytes": info.file_size})
            if DEX_RE.match(Path(name).name):
                data = archive.read(name)
                report["dex"].append({"name": name, "size_bytes": len(data), "sha256": sha256(data)})
                for key, pattern in INDICATORS.items():
                    found = {m.decode("ascii", "ignore") for m in pattern.findall(data)}
                    report["indicators"][key].extend(sorted(found))
    for key in report["indicators"]:
        report["indicators"][key] = sorted(set(report["indicators"][key]))
    return report

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="APK or XAPK file")
    parser.add_argument("--output", type=Path, help="Write JSON report to this path")
    args = parser.parse_args()
    if not args.package.is_file():
        parser.error(f"not a file: {args.package}")
    try:
        result = inspect(args.package)
    except (zipfile.BadZipFile, OSError) as exc:
        parser.error(str(exc))
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
